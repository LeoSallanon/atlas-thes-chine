// Assemble le site statique dans web/dist (aucun bundler : fichiers copiés tels quels, chemins relatifs).
import { cpSync, rmSync, mkdirSync, writeFileSync, existsSync } from 'node:fs';
import { join, dirname } from 'node:path';
import { fileURLToPath } from 'node:url';
const here = dirname(fileURLToPath(import.meta.url));
const out = join(here, 'dist');
rmSync(out, { recursive: true, force: true });
mkdirSync(join(out, 'vendor'), { recursive: true });
cpSync(join(here, 'index.html'), join(out, 'index.html'));
cpSync(join(here, 'src'), join(out, 'src'), { recursive: true });
cpSync(join(here, 'public'), out, { recursive: true });
const ml = join(here, 'node_modules', 'maplibre-gl', 'dist');
if (!existsSync(ml)) { console.error('maplibre-gl absent : lancer « npm ci » dans web/'); process.exit(1); }
for (const f of ['maplibre-gl.js', 'maplibre-gl.css', 'LICENSE.txt']) cpSync(join(ml, f), join(out, 'vendor', f === 'LICENSE.txt' ? 'maplibre-gl-LICENSE.txt' : f));
writeFileSync(join(out, '.nojekyll'), '');
console.log('site assemblé dans', out);
