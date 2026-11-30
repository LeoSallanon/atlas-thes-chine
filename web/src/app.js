/* Atlas des thés de Chine — application web (MapLibre GL JS, sans tuiles externes).
   Toutes les données viennent de data/atlas.json (base canonique partagée avec la planche PDF). */
const maplibregl = window.maplibregl;
const $ = (s, el = document) => el.querySelector(s);
const esc = (s) => String(s ?? '').replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
const norm = (s) => String(s ?? '').normalize('NFD').replace(/[̀-ͯ]/g, '').replace(/[’'`\-]/g, ' ').toLowerCase();
const slug = (s) => norm(s).replace(/\s+/g, '-');

const STATUS = { 'indicatif': 'Indicative (source partielle)', 'non documenté': 'Non documentée', 'contesté': 'Contestée par les études', 'étayé': 'Étayée' };
const CITY_CAT = { 'capitale': 'capitale', 'capitale provinciale': 'cprov', 'métropole': 'metro', 'ville principale (Taïwan)': 'cprov', 'ville historique / touristique': 'hist', 'capitale étrangère': 'etrangere' };

const state = { mode: 'orig', fam: new Set(), cls: new Set(), status: new Set(), q: '', sort: ['no', 1], selected: null };
let A, FAM, AGE, PLACES, SRC, CLAIMS, map;

async function getJSON(u) { const r = await fetch(u); if (!r.ok) throw new Error(u + ' ' + r.status); return r.json(); }

function clsOf(t) { return state.mode === 'orig' ? t.original_class : t.age_reviewed_class; }
function colorOf(t) {
  const c = clsOf(t);
  if (!c) return { hex: '#E4DED3', text: '#1F1B16', na: true };
  return FAM[t.family].ramp[c - 1];
}
function badgeHTML(t) {
  const c = colorOf(t), k = clsOf(t);
  const cl = ['badge', 'st-' + slug(t.age_evidence_status)];
  if (c.na) cl.push('na');
  if (t.scented === 'jasmin') cl.push('jasmin');
  return `<span class="${cl.join(' ')}" style="--bg:${c.hex};--fg:${c.text}">${t.display_no}<i>${k ?? '–'}</i></span>`;
}
function teaLabel(t) {
  const k = clsOf(t);
  return `${t.display_no} ${t.name_fr}, ${FAM[t.family].label.toLowerCase()}, ${k ? 'classe ' + k + ' (' + AGE[k] + ')' : 'classe révisée non établie'}, durée ${t.age_evidence_status}`;
}

function matches(t) {
  if (state.fam.size && !state.fam.has(t.family)) return false;
  const k = clsOf(t) ?? 0;
  if (state.cls.size && !state.cls.has(k)) return false;
  if (state.status.size && !state.status.has(t.age_evidence_status)) return false;
  if (state.q) {
    const hay = norm([t.display_no, t.original_label, t.name_fr, t.name_pinyin, t.name_zh, t.aliases, t.original_region,
      ...t.places.map((r) => { const p = PLACES[r.place_id]; return p ? [p.name_fr, p.name_pinyin, p.name_zh, p.province].join(' ') : ''; })].join(' '));
    if (!state.q.split(/\s+/).every((w) => hay.includes(w))) return false;
  }
  return true;
}
const visible = () => A.teas.filter(matches);

/* ------------------------------------------------------------ couches de la carte */
function placeFeatures(teas) {
  const byPlace = new Map();
  for (const t of teas) for (const r of t.places) {
    const p = PLACES[r.place_id];
    if (!p || p.geom_kind !== 'point') continue;
    if (!byPlace.has(p.place_id)) byPlace.set(p.place_id, []);
    if (!byPlace.get(p.place_id).includes(t)) byPlace.get(p.place_id).push(t);
  }
  return {
    type: 'FeatureCollection',
    features: [...byPlace].map(([pid, ts], i) => ({
      type: 'Feature', id: i + 1,
      geometry: { type: 'Point', coordinates: [PLACES[pid].lon, PLACES[pid].lat] },
      properties: { pid, n: ts.length, teas: ts.sort((a, b) => a.display_no - b.display_no).map((t) => t.tea_id).join(',') },
    })),
  };
}

function hatchImage() {
  const s = 12, c = document.createElement('canvas'); c.width = c.height = s;
  const g = c.getContext('2d'); g.strokeStyle = 'rgba(181,82,59,0.55)'; g.lineWidth = 1.6;
  for (const o of [-s, 0, s]) { g.beginPath(); g.moveTo(o, s); g.lineTo(o + s, 0); g.stroke(); }
  return g.getImageData(0, 0, s, s);
}

function buildStyle(layers) {
  const coords = layers.image_coordinates;
  const gj = (f) => ({ type: 'geojson', data: 'data/' + f + '.geojson' });
  return {
    version: 8,
    sources: {
      relief: { type: 'image', url: 'data/relief.jpg', coordinates: coords },
      koppen: { type: 'image', url: 'data/koppen.png', coordinates: coords },
      lakes: gj('lakes'), rivers: gj('rivers'), coast: gj('coastline'), plines: gj('province_lines'),
      bland: gj('boundaries_land'), bdisp: gj('boundaries_disputed'), darea: gj('disputed_areas'), kq: gj('koppen_c_limit'),
      places: { type: 'geojson', data: { type: 'FeatureCollection', features: [] }, cluster: true, clusterRadius: 46, clusterMaxZoom: 6,
        clusterProperties: { n: ['+', ['get', 'n']] } },
    },
    layers: [
      { id: 'bg', type: 'background', paint: { 'background-color': '#DCE6EA' } },
      { id: 'relief', type: 'raster', source: 'relief', paint: { 'raster-fade-duration': 0 } },
      { id: 'koppen', type: 'raster', source: 'koppen', layout: { visibility: 'none' }, paint: { 'raster-opacity': 0.78, 'raster-fade-duration': 0 } },
      { id: 'lakes', type: 'fill', source: 'lakes', paint: { 'fill-color': '#DCE6EA', 'fill-outline-color': '#9BB3BF' } },
      { id: 'rivers', type: 'line', source: 'rivers', paint: { 'line-color': '#7FA3B5', 'line-width': ['interpolate', ['linear'], ['zoom'], 3, ['case', ['<=', ['get', 'scalerank'], 2], 1.2, 0.5], 7, ['case', ['<=', ['get', 'scalerank'], 2], 2.4, 1.1]] } },
      { id: 'darea', type: 'fill', source: 'darea', paint: { 'fill-pattern': 'hatch' } },
      { id: 'plines', type: 'line', source: 'plines', paint: { 'line-color': '#9A8F80', 'line-width': ['interpolate', ['linear'], ['zoom'], 3, 0.5, 7, 1.2] } },
      { id: 'coast', type: 'line', source: 'coast', paint: { 'line-color': '#6F8C99', 'line-width': 0.5 } },
      { id: 'bland-halo', type: 'line', source: 'bland', paint: { 'line-color': '#FFFFFF', 'line-width': 3, 'line-opacity': 0.75 } },
      { id: 'bland', type: 'line', source: 'bland', paint: { 'line-color': '#4A3F35', 'line-width': 1.1 } },
      { id: 'bdisp', type: 'line', source: 'bdisp', paint: { 'line-color': '#B5523B', 'line-width': 1.1, 'line-dasharray': [3, 2] } },
      { id: 'kq', type: 'line', source: 'kq', paint: { 'line-color': '#7A2E1F', 'line-width': 2, 'line-dasharray': [5, 2, 1, 2], 'line-opacity': 0.9 } },
      { id: 'places-hit', type: 'circle', source: 'places', paint: { 'circle-radius': 3, 'circle-opacity': 0 } },
    ],
  };
}

const LAYER_UI = [
  { id: 'relief', label: 'Relief (Copernicus DEM GLO-90)', layers: ['relief'], on: true },
  { id: 'koppen', label: 'Climat Köppen–Geiger (Rubel et al.)', layers: ['koppen'], on: false },
  { id: 'kq', label: 'Limite des climats C (repère Qinling–Huaihe, dérivée)', layers: ['kq'], on: true },
  { id: 'rivers', label: 'Fleuves, rivières et lacs', layers: ['rivers', 'lakes'], on: true },
  { id: 'plines', label: 'Limites de provinces', layers: ['plines'], on: true },
  { id: 'darea', label: 'Territoires contestés (hachures)', layers: ['darea', 'bdisp'], on: true },
  { id: 'prov', label: 'Noms de provinces', css: 'hide-prov', on: true },
  { id: 'cities', label: 'Villes', css: 'hide-cities', on: true },
];

/* ------------------------------------------------------------ marqueurs HTML (badges accessibles) */
const markers = new Map();
let labelMarkers = [];
function stackCols(n) { return n <= 3 ? 1 : n <= 8 ? 2 : 3; }
function placeMarkerEl(pid, ids) {
  const p = PLACES[pid];
  const el = document.createElement('div');
  el.className = 'mk';
  const teas = ids.map((id) => A.teas.find((t) => t.tea_id === id));
  el.innerHTML = `<div class="stack" style="--cols:${stackCols(teas.length)}">${teas.map((t) =>
    `<button type="button" data-tea="${t.tea_id}" aria-label="${esc(teaLabel(t) + ' — ' + p.name_fr)}">${badgeHTML(t)}</button>`).join('')}</div>
    <div class="stem"></div><div class="dot ${p.spatial_precision_km >= 30 ? 'wide' : ''}" title="${esc(p.name_fr)} — précision ≈ ${p.spatial_precision_km} km"></div>
    <div class="plabel">${esc(shortName(p))}</div>`;
  el.addEventListener('click', (e) => { const b = e.target.closest('button[data-tea]'); if (b) { e.stopPropagation(); select(b.dataset.tea, { fly: false }); } });
  return el;
}
function shortName(p) { return p.name_fr.replace(/^(Xian|District|Massif|Monts?|Col|Village|Bourg|Ville|Préfecture) (de |du |d’)?/i, (m) => /Monts?/i.test(m) ? m : '').replace(/\s*\(.*\)$/, ''); }

function refreshMarkers() {
  if (!map.getSource('places') || !map.isSourceLoaded('places')) return;
  const seen = new Set();
  for (const f of map.querySourceFeatures('places')) {
    const pr = f.properties, key = pr.cluster ? 'c' + pr.cluster_id : 'p' + pr.pid;
    if (seen.has(key)) continue; seen.add(key);
    let m = markers.get(key);
    if (!m) {
      let el;
      if (pr.cluster) {
        el = document.createElement('button');
        el.type = 'button'; el.className = 'cluster'; el.textContent = pr.n;
        el.setAttribute('aria-label', `Groupe de ${pr.n} badges (thé × lieu) : zoomer pour les détailler`);
        el.addEventListener('click', async () => {
          const z = await map.getSource('places').getClusterExpansionZoom(pr.cluster_id);
          map.easeTo({ center: f.geometry.coordinates, zoom: Math.min(z + 0.3, 10) });
        });
        m = new maplibregl.Marker({ element: el }).setLngLat(f.geometry.coordinates);
      } else {
        el = placeMarkerEl(pr.pid, pr.teas.split(','));
        m = new maplibregl.Marker({ element: el, anchor: 'bottom', offset: [0, 14] }).setLngLat(f.geometry.coordinates);
      }
      markers.set(key, m);
    }
    if (!m._added) { m.addTo(map); m._added = true; }
  }
  for (const [k, m] of markers) if (!seen.has(k) && m._added) { m.remove(); m._added = false; }
  highlightSelected();
}
function resetMarkers() { for (const m of markers.values()) m.remove(); markers.clear(); }

async function addLabels() {
  const [cities, provs] = await Promise.all([getJSON('data/cities.geojson'), getJSON('data/province_labels.geojson')]);
  const teaCity = new Set(['Hangzhou', 'Fuzhou', 'Kunming', 'Suzhou']);
  for (const f of cities.features) {
    const c = f.properties; if (teaCity.has(c.name_fr)) continue;
    const el = document.createElement('div');
    el.className = 'city ' + (CITY_CAT[c.category] || '');
    el.dataset.minz = { capitale: 3, cprov: 4.6, metro: 4.6, hist: 5.6, etrangere: 4 }[CITY_CAT[c.category]] ?? 5;
    el.textContent = c.name_fr; el.setAttribute('aria-hidden', 'true');
    const right = c.name_fr === 'Macao';  // évite le chevauchement avec Hong Kong
    if (right) el.style.flexDirection = 'row-reverse';
    labelMarkers.push(new maplibregl.Marker({ element: el, anchor: right ? 'right' : 'left', offset: [right ? 4 : -4, 0] }).setLngLat(f.geometry.coordinates).addTo(map));
  }
  for (const f of provs.features) {
    const el = document.createElement('div');
    el.className = 'prov'; el.dataset.minz = 4; el.dataset.maxz = 7.5; el.textContent = f.properties.label; el.setAttribute('aria-hidden', 'true');
    labelMarkers.push(new maplibregl.Marker({ element: el }).setLngLat(f.geometry.coordinates).addTo(map));
  }
  zoomLabels();
}
function zoomLabels() {
  const z = map.getZoom();
  for (const m of labelMarkers) {
    const el = m.getElement();
    el.style.visibility = (z >= +el.dataset.minz && (!el.dataset.maxz || z <= +el.dataset.maxz)) ? 'visible' : 'hidden';
  }
}

/* ------------------------------------------------------------ filtres, recherche, tableau */
function chip(name, value, html, checked = false) {
  return `<label><input type="checkbox" name="${name}" value="${esc(value)}" ${checked ? 'checked' : ''}> ${html}</label>`;
}
function buildFilters() {
  $('#f-family').innerHTML = Object.entries(FAM).map(([k, f]) => chip('fam', k, `<span class="sw" style="background:${f.ramp[3].hex}"></span>${esc(f.label)}`)).join('');
  buildClassChips();
  $('#f-status').innerHTML = ['indicatif', 'non documenté', 'contesté'].map((s) => chip('status', s, esc(STATUS[s]))).join('');
  document.addEventListener('change', (e) => {
    const t = e.target;
    if (t.name === 'fam') toggle(state.fam, t.value, t.checked);
    else if (t.name === 'cls') toggle(state.cls, +t.value, t.checked);
    else if (t.name === 'status') toggle(state.status, t.value, t.checked);
    else if (t.name === 'mode') { state.mode = t.value; state.cls.clear(); buildClassChips(); resetMarkers(); }
    else if (t.name === 'layer') return setLayer(t.value, t.checked);
    else return;
    update();
  });
  $('#q').addEventListener('input', (e) => { state.q = norm(e.target.value.trim()); update(); });
  $('#q').addEventListener('keydown', (e) => { if (e.key === 'Enter') { const v = visible(); if (v.length) select(v[0].tea_id, { fly: true }); } });
  $('#reset').addEventListener('click', () => {
    state.fam.clear(); state.cls.clear(); state.status.clear(); state.q = ''; $('#q').value = '';
    document.querySelectorAll('#f-family input, #f-class input, #f-status input').forEach((i) => { i.checked = false; });
    update();
  });
}
function buildClassChips() {
  const ks = [1, 2, 3, 4, 5, 6];
  let html = ks.map((k) => chip('cls', k, `${k} · ${esc(AGE[k])}`)).join('');
  if (state.mode === 'rev') html += chip('cls', 0, 'non établie');
  $('#f-class').innerHTML = html;
  $('#mode-hint').textContent = state.mode === 'orig'
    ? 'Classe attribuée par la liste fournie (hypothèse de travail, conservée telle quelle).'
    : 'Classe révisée seulement quand une source la soutient ; sinon « non établie » (badge grisé).';
}
function toggle(set, v, on) { on ? set.add(v) : set.delete(v); }

function update() {
  const v = visible();
  const nPts = v.filter((t) => t.places.some((r) => PLACES[r.place_id]?.geom_kind === 'point')).length;
  $('#count').textContent = `${v.length} entrée${v.length > 1 ? 's' : ''} sur ${A.teas.length} (${nPts} cartographiée${nPts > 1 ? 's' : ''})`;
  if (map && map.getSource('places')) { map.getSource('places').setData(placeFeatures(v)); resetMarkers(); }
  renderTable(v);
}

function sortKey(t, k) {
  return { no: t.display_no, name: norm(t.name_fr), family: t.family, cls: t.original_class, rev: t.age_reviewed_class ?? 9, status: t.age_evidence_status }[k];
}
function renderTable(v) {
  const [k, dir] = state.sort;
  const rows = [...v].sort((a, b) => (sortKey(a, k) > sortKey(b, k) ? 1 : sortKey(a, k) < sortKey(b, k) ? -1 : a.display_no - b.display_no) * dir);
  $('#teatable tbody').innerHTML = rows.map((t) => {
    const pl = t.places.map((r) => { const p = PLACES[r.place_id]; return p ? `${esc(p.name_fr)} <span class="pin">${esc(r.role)}${p.geom_kind === 'point' ? ` · ±${p.spatial_precision_km} km` : ' · non cartographié'}</span>` : ''; }).join('');
    const o = FAM[t.family].ramp[t.original_class - 1];
    const r = t.age_reviewed_class ? FAM[t.family].ramp[t.age_reviewed_class - 1] : null;
    return `<tr data-tea="${t.tea_id}" class="${state.selected === t.tea_id ? 'selected' : ''}">
      <td>${t.display_no}</td>
      <td><strong>${esc(t.name_fr)}</strong><span class="pin">${esc(t.name_pinyin)} · <span lang="zh">${esc(t.name_zh)}</span> · liste : « ${esc(t.original_label)} »</span></td>
      <td><span class="sw" style="background:${FAM[t.family].ramp[3].hex}"></span> ${esc(FAM[t.family].label)}${t.scented ? ' (parfumé)' : ''}</td>
      <td><span class="sw" style="background:${o.hex}"></span> ${t.original_class} · ${esc(AGE[t.original_class])}</td>
      <td>${r ? `<span class="sw" style="background:${r.hex}"></span> ${t.age_reviewed_class} · ${esc(AGE[t.age_reviewed_class])}` : '<span class="pin">non établie</span>'}</td>
      <td><span class="tag ${slug(t.age_evidence_status)}">${esc(t.age_evidence_status)}</span></td>
      <td>${pl}</td>
      <td><button type="button" class="btn small" data-see="${t.tea_id}" aria-label="Voir la fiche de ${esc(t.name_fr)}">Voir</button></td></tr>`;
  }).join('');
  document.querySelectorAll('#teatable th').forEach((th) => {
    const b = th.querySelector('button'); if (!b) return;
    th.setAttribute('aria-sort', b.dataset.k === k ? (dir > 0 ? 'ascending' : 'descending') : 'none');
  });
}

/* ------------------------------------------------------------ fiche */
function srcLink(id) {
  const s = SRC[id]; if (!s) return esc(id);
  const label = `${s.short || s.title}`;
  return s.url ? `<a href="${esc(s.url)}" rel="noopener" target="_blank">${esc(label)}</a> <span class="pin" style="display:inline">(${esc(s.source_type || '')}${s.reliability ? ', ' + esc(s.reliability) : ''})</span>` : esc(label);
}
function renderCard(t) {
  const c = $('#card');
  const claims = (CLAIMS[t.tea_id] || []);
  const places = t.places.map((r) => {
    const p = PLACES[r.place_id]; if (!p) return '';
    const geo = p.geom_kind === 'point'
      ? `${p.lat.toFixed(3)}° N, ${p.lon.toFixed(3)}° E · précision ≈ ${p.spatial_precision_km} km · coordonnées : ${srcLink(p.coord_source_id)}${p.dem_m != null ? ` · altitude du point ≈ ${p.dem_m} m (MNE)` : ''}${p.koppen ? ` · Köppen ${esc(p.koppen)}` : ''}`
      : 'lien régional : aucun point ni contour établi, non cartographié';
    return `<li><strong>${esc(p.name_fr)}</strong> (${esc(p.province)}) — ${esc(r.role)}<br><span class="pin">${geo}</span>${p.notes ? `<span class="pin">${esc(p.notes)}</span>` : ''}</li>`;
  }).join('');
  const k0 = t.original_class, k1 = t.age_reviewed_class;
  c.innerHTML = `<button type="button" class="btn small close" aria-label="Fermer la fiche">Fermer</button>
    <p class="pin" style="margin:0">${badgeHTML(t)} Entrée n° ${t.display_no}</p>
    <h3 id="card-title">${esc(t.name_fr)}</h3>
    <div class="zh"><span lang="zh">${esc(t.name_zh)}</span> · ${esc(t.name_pinyin)}${t.aliases ? ' · ' + esc(t.aliases) : ''}</div>
    <dl>
      <dt>Famille</dt><dd>${esc(FAM[t.family].label)}${t.scented ? ' — parfumé (' + esc(t.scented) + ')' : ''} · ${esc(t.processing)}</dd>
      <dt>Liste d’origine</dt><dd>« ${esc(t.original_label)} » — classe ${k0} (${esc(AGE[k0])}) ; texte : « ${esc(t.original_text)} » ; région : ${esc(t.original_region)}</dd>
      <dt>Classe révisée</dt><dd>${k1 ? `${k1} (${esc(AGE[k1])}), ${esc(t.age_kind)}` : 'non établie faute de source suffisante'}</dd>
      <dt>Statut de la durée</dt><dd><span class="tag ${slug(t.age_evidence_status)}">${esc(t.age_evidence_status)}</span> ${t.age_sources ? '— ' + t.age_sources.split(';').map(srcLink).join(' ; ') : ''}</dd>
      <dt>Conservation</dt><dd>${esc(t.storage_conditions_note)}</dd>
      <dt>Origine</dt><dd>confiance ${esc(t.origin_confidence)} ${t.origin_sources ? '— ' + t.origin_sources.split(';').map(srcLink).join(' ; ') : ''}</dd>
    </dl>
    ${t.notes_public ? `<p>${esc(t.notes_public)}</p>` : ''}
    ${t.corrections ? `<h4>Corrections par rapport à la liste</h4><p>${esc(t.corrections)}</p>` : ''}
    <h4>Lieux</h4><ul>${places}</ul>
    ${claims.length ? `<h4>Affirmations sourcées</h4>${claims.map((cl) => `<blockquote lang="${/[a-z]/i.test(cl.quote) && !/[éèàç]/.test(cl.quote) ? 'en' : 'fr'}">« ${esc(cl.quote)} »</blockquote><p class="pin">${esc(cl.statement_fr)} — ${srcLink(cl.source_id)} · ${esc(cl.support)}, confiance ${esc(cl.confidence)}</p>`).join('')}` : ''}
    <p class="hint">${esc(A.meta.disclaimer)}</p>`;
  c.hidden = false;
  c.setAttribute('aria-labelledby', 'card-title');
  c.querySelector('.close').addEventListener('click', () => { state.selected = null; c.hidden = true; highlightSelected(); renderTable(visible()); });
}
function select(id, { fly = true } = {}) {
  const t = A.teas.find((x) => x.tea_id === id); if (!t) return;
  state.selected = id;
  renderCard(t);
  renderTable(visible());
  const pts = t.places.map((r) => PLACES[r.place_id]).filter((p) => p && p.geom_kind === 'point');
  if (fly && pts.length && map) {
    if (pts.length === 1) map.flyTo({ center: [pts[0].lon, pts[0].lat], zoom: Math.max(map.getZoom(), 6.5) });
    else {
      const b = new maplibregl.LngLatBounds(); pts.forEach((p) => b.extend([p.lon, p.lat]));
      map.fitBounds(b, { padding: 90, maxZoom: 7 });
    }
  }
  highlightSelected();
  const card = $('#card'); card.scrollIntoView({ block: 'nearest' }); card.focus({ preventScroll: true });
}
function highlightSelected() {
  for (const m of markers.values()) {
    const el = m.getElement();
    el.classList.toggle('selected', !!state.selected && !!el.querySelector(`[data-tea="${state.selected}"]`));
  }
}
function setLayer(id, on) {
  if (!map) return;
  const L = LAYER_UI.find((l) => l.id === id);
  if (L.layers) for (const l of L.layers) map.setLayoutProperty(l, 'visibility', on ? 'visible' : 'none');
  if (L.css) $('#map').classList.toggle(L.css, !on);
  if (id === 'koppen') $('#kg-legend').hidden = !on;
}

/* ------------------------------------------------------------ démarrage */
async function main() {
  const [atlas, layers] = await Promise.all([getJSON('data/atlas.json'), getJSON('data/layers.json')]);
  A = atlas; FAM = A.tokens.families; AGE = A.tokens.age_classes;
  PLACES = Object.fromEntries(A.places.map((p) => [p.place_id, p]));
  SRC = Object.fromEntries(A.sources.map((s) => [s.source_id, s]));
  CLAIMS = {}; for (const c of A.claims) (CLAIMS[c.tea_id] ||= []).push(c);
  buildFilters();
  $('#layers').innerHTML = LAYER_UI.map((l) => `<label><input type="checkbox" name="layer" value="${l.id}" ${l.on ? 'checked' : ''}> ${esc(l.label)}</label>`).join('');
  $('#kg-legend').innerHTML = layers.koppen.groups.map((g) => `<div><span class="sw" style="background:${g.color}"></span>${esc(g.label)}</div>`).join('');
  $('#teatable thead').addEventListener('click', (e) => {
    const b = e.target.closest('button[data-k]'); if (!b) return;
    state.sort = [b.dataset.k, state.sort[0] === b.dataset.k ? -state.sort[1] : 1]; renderTable(visible());
  });
  $('#teatable tbody').addEventListener('click', (e) => {
    const b = e.target.closest('button[data-see]'); if (!b) return;
    select(b.dataset.see, { fly: true });
    document.getElementById('map').scrollIntoView({ behavior: 'smooth', block: 'start' });
  });

  update();  // tableau, recherche et filtres utilisables même si la carte ne peut pas s'afficher
  if (!maplibregl || (maplibregl.supported && !maplibregl.supported())) return noMap('WebGL indisponible');
  try {
  map = new maplibregl.Map({
    container: 'map', style: buildStyle(layers), bounds: [[73, 17.5], [135, 50]], fitBoundsOptions: { padding: 10 },
    maxBounds: [[52, 0], [158, 62]], minZoom: 2.3, maxZoom: 10, hash: 'vue', attributionControl: false, renderWorldCopies: false,
  });
  window.__map = map;
  map.addControl(new maplibregl.AttributionControl({ compact: true, customAttribution: [
    'Relief : Copernicus DEM GLO-90 © DLR e.V. 2010-2014 et © Airbus Defence and Space GmbH 2014-2018, fourni par l’UE et l’ESA',
    'Fond : Natural Earth', 'Climat : Köppen–Geiger, Rubel et al.', 'Lieux : GeoNames (CC BY 4.0), Wikipédia', 'Thés : sources citées dans chaque fiche'] }));
  map.addControl(new maplibregl.NavigationControl({ showCompass: false }), 'top-left');
  map.addControl(new maplibregl.ScaleControl({ maxWidth: 140, unit: 'metric' }), 'bottom-left');
  map.addControl(new maplibregl.FullscreenControl(), 'top-left');
  map.on('styleimagemissing', (e) => { if (e.id === 'hatch' && !map.hasImage('hatch')) map.addImage('hatch', hatchImage()); });
  map.on('load', async () => {
    if (!map.hasImage('hatch')) map.addImage('hatch', hatchImage());
    map.getSource('places').setData(placeFeatures(visible()));
    await addLabels();
    update();
    document.querySelector('.maplibregl-ctrl-attrib')?.classList.remove('maplibregl-compact-show');
    document.documentElement.dataset.ready = '1';
  });
  map.on('render', refreshMarkers);
  map.on('zoom', zoomLabels);
  const want = new URLSearchParams(location.search).get('the');
  if (want) map.once('idle', () => select(want.toUpperCase()));
  } catch (e) { console.warn(e); noMap(e.message); }
}
function noMap(why) {
  map = null;
  $('#map').innerHTML = `<div class="nomap"><p><strong>La carte interactive ne peut pas s’afficher dans ce navigateur</strong> (${esc(why)}).</p>
    <p>Le tableau des 51 entrées, la recherche et les fiches restent disponibles, ainsi que la <a href="atlas-thes-chine-A3.pdf">planche A3 en PDF</a>.</p>
    <img src="apercu.png" alt="Aperçu de la planche A3 de l’atlas" loading="lazy"></div>`;
  document.documentElement.dataset.ready = '1';
  const want = new URLSearchParams(location.search).get('the'); if (want) select(want.toUpperCase());
}
main().catch((e) => { console.error(e); $('#count').textContent = 'Erreur de chargement des données : ' + e.message; });
