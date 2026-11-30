"""Palette perceptuelle OKLCH : teinte = famille, chroma + luminosité = classe de durée (1→6).
Sortie : styles/tokens.json (utilisé par le PDF et le site)."""
import json, os, sys
from coloraide import Color
sys.path.insert(0, os.path.dirname(__file__))
from common import ROOT
FAM = {  # base proposée par le cahier des charges (ajustée)
 'vert': ('Thés verts', '#397A40'), 'jaune': ('Thés jaunes', '#B08A20'), 'blanc': ('Thés blancs', '#A6A39A'),
 'oolong': ('Oolongs (wulong)', '#B16E35'), 'rouge': ('Thés rouges (hong cha)', '#A43839'),
 'heicha': ('Hei cha (hors pu’er)', '#57505F'), 'sheng': ('Pu’er sheng (cru)', '#65752D'), 'shu': ('Pu’er shu (mûr)', '#6D4030')}
out = {'families': {}, 'age_classes': {
  '1': '6–12 mois', '2': '1–2 ans', '3': '2–5 ans', '4': '5–15 ans', '5': '15–30 ans', '6': '> 30 ans'}}
for k, (label, hexa) in FAM.items():
    base = Color(hexa).convert('oklch')
    L0, C0, H = base['lightness'], base['chroma'], base['hue']
    if k == 'blanc':  # famille quasi neutre : légère dominante chaude, progression surtout en luminosité
        H = 85; C0 = 0.03
    ramp = []
    for i in range(6):
        t = i / 5
        L = 0.86 - 0.42 * t if k != 'blanc' else 0.93 - 0.45 * t
        C = (0.035 + (C0 * 1.25 - 0.035) * t) if k != 'blanc' else 0.012 + 0.05 * t
        c = Color('oklch', [L, C, H])
        c = c.fit('srgb', method='oklch-chroma')
        hx = c.convert('srgb').to_string(hex=True)
        # couleur du chiffre : meilleur contraste WCAG entre encre sombre et blanc
        dark, white = Color('#1f1b16'), Color('#ffffff')
        txt = '#1f1b16' if c.contrast(dark) >= c.contrast(white) else '#ffffff'
        ramp.append({'class': i + 1, 'hex': hx, 'text': txt, 'contrast': round(max(c.contrast(dark), c.contrast(white)), 2),
                     'L': round(L, 3), 'C': round(c.convert('oklch')['chroma'], 3), 'gray': round(c.convert('srgb').luminance(), 3)})
    out['families'][k] = {'label': label, 'base': hexa, 'hue': round(H, 1), 'ramp': ramp}
out['ui'] = {'paper': '#F7F3EA', 'ink': '#1F1B16', 'ink_soft': '#5B544A', 'sea': '#DCE6EA', 'sea_label': '#5E7F8F', 'border': '#4A3F35',
             'province': '#9A8F80', 'river': '#7FA3B5', 'land_out': '#ECE6DA', 'china': '#F7F3EA', 'disputed': '#B5523B', 'accent': '#7A2E1F'}
os.makedirs(os.path.join(ROOT, 'styles'), exist_ok=True)
json.dump(out, open(os.path.join(ROOT, 'styles', 'tokens.json'), 'w'), indent=1, ensure_ascii=False)
for k, v in out['families'].items():
    print(k, [(r['hex'], r['text'], r['contrast']) for r in v['ramp']])
