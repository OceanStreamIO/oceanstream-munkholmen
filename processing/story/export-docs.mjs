// Stage a PostDoc source bundle; publishing or copying into oceanstream-docs is separate.
import { cp, mkdir, readFile, writeFile } from 'node:fs/promises';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { style, basemaps, overlays } from './map-style.mjs';

const root = fileURLToPath(new URL('../../', import.meta.url));
const out = path.join(root, 'output/postdoc');
const folders = ['docs/stories/munkholmen', 'src/layouts', 'src/includes', 'src/js', 'src/css', 'src/public/stories/munkholmen'];
for (const folder of folders) await mkdir(path.join(out, folder), { recursive: true });
let content = await readFile(path.join(root, 'site/content/index.md'), 'utf8');
// Per-story configuration preserves the docs site's existing defaults for other maps.
content = content.replace('layout: floating\n', `layout: floating\nstyle: ${JSON.stringify(style)}\nbasemaps: ${JSON.stringify(basemaps)}\noverlays: ${JSON.stringify(overlays)}\npmtiles: {overzoom: [bathy_hr, bathy_gmrt]}\npopups: {munkholmen-buoy: 'Munkholmen buoy · 63.4575° N, 10.3722° E · Nominal mooring position'}\n`);
await writeFile(path.join(out, 'docs/stories/munkholmen/index.md'), content);
let layout = await readFile(path.join(root, 'site/layouts/munkholmen.ejs'), 'utf8');
layout = layout.replace('/site/styles.css', '/src/css/munkholmen.css').replace('/site/story.js', '/src/js/munkholmen.js');
await writeFile(path.join(out, 'src/layouts/munkholmen.ejs'), layout);
await cp(path.join(root, 'site/includes/munkholmen-diagram.ejs'), path.join(out, 'src/includes/munkholmen-diagram.ejs'));
await cp(path.join(root, 'site/story.js'), path.join(out, 'src/js/munkholmen.js'));
await cp(path.join(root, 'site/styles.css'), path.join(out, 'src/css/munkholmen.css'));
for (const name of ['assets', 'article.html', 'styles.css']) {
  await cp(path.join(root, 'site/public', name), path.join(out, 'src/public/stories/munkholmen', name), { recursive: true });
}
await writeFile(path.join(out, 'README.md'), '# Munkholmen PostDoc source bundle\n\nMerge the `docs/` and `src/` directories into oceanstream-docs. The page will be `/stories/munkholmen/index.html`. The map style is embedded in this page and leaves other storymaps unchanged. Rebuild with `npm run build` in oceanstream-docs.\n');
console.log(`Prepared docs source bundle: ${out}`);
