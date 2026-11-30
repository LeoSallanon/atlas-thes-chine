// Serveur statique de test : sert web/dist sous le préfixe /atlas-thes-chine/ (comme GitHub Pages).
import { createServer } from 'node:http';
import { readFile, stat } from 'node:fs/promises';
import { join, extname, normalize, dirname } from 'node:path';
import { fileURLToPath } from 'node:url';
const root = join(dirname(fileURLToPath(import.meta.url)), 'dist');
const BASE = '/atlas-thes-chine/';
const TYPES = { '.html': 'text/html; charset=utf-8', '.js': 'text/javascript', '.css': 'text/css', '.json': 'application/json', '.geojson': 'application/geo+json',
  '.png': 'image/png', '.jpg': 'image/jpeg', '.pdf': 'application/pdf', '.woff2': 'font/woff2', '.txt': 'text/plain', '.md': 'text/plain' };
export function serve(port = 0) {
  const srv = createServer(async (req, res) => {
    const url = decodeURIComponent(new URL(req.url, 'http://x').pathname);
    if (!url.startsWith(BASE)) { res.writeHead(404); return res.end('hors du chemin de base'); }
    let p = normalize(join(root, url.slice(BASE.length)));
    if (!p.startsWith(root)) { res.writeHead(403); return res.end(); }
    try { if ((await stat(p)).isDirectory()) p = join(p, 'index.html'); const b = await readFile(p);
      res.writeHead(200, { 'content-type': TYPES[extname(p)] || 'application/octet-stream' }); res.end(b);
    } catch { res.writeHead(404); res.end('404'); }
  });
  return new Promise((ok) => srv.listen(port, '127.0.0.1', () => ok(srv)));
}
if (process.argv[1] === fileURLToPath(import.meta.url)) {
  const s = await serve(+process.env.PORT || 8080);
  console.log(`http://127.0.0.1:${s.address().port}${BASE}`);
}
