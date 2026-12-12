// Refresh public archive names without executing remote JavaScript.
import { readFile, writeFile } from 'node:fs/promises';

const root = new URL('../../', import.meta.url);
const base = 'https://basemap.oceanstream.io';
async function json(url) {
  const response = await fetch(url, { signal: AbortSignal.timeout(30000) });
  if (!response.ok) throw new Error(`${response.status}: ${url}`);
  return response.json();
}
const [style, versions] = await Promise.all([json(`${base}/style.json`), json(`${base}/tiles/versions.json`)]);
const previous = JSON.parse(await readFile(new URL('site/assets/data/oceanstream-style.json', root)));
const replacements = [];
for (const [name, source] of Object.entries(style.sources)) {
  if (!source.url?.startsWith('pmtiles://')) continue;
  const archive = versions.archives[name];
  if (!archive?.path?.match(/^v\/[a-z0-9_-]+\.pmtiles$/)) throw new Error(`No published archive for ${name}`);
  const url = `${base}/tiles/${archive.path}`;
  const response = await fetch(url, { headers: { Range: 'bytes=0-126', Origin: 'http://localhost:5194' }, signal: AbortSignal.timeout(30000) });
  const header = new Uint8Array(await response.arrayBuffer());
  if (response.status !== 206 || new TextDecoder().decode(header.slice(0, 7)) !== 'PMTiles') throw new Error(`Invalid PMTiles range: ${name} (${response.status})`);
  if (!response.headers.get('access-control-allow-origin')) throw new Error(`Missing CORS: ${name}`);
  if (source.url !== `pmtiles://${url}`) replacements.push({ source: name, previous: source.url, current: `pmtiles://${url}` });
  source.url = `pmtiles://${url}`;
}
style.metadata = { ...style.metadata, 'oceanstream:archive-manifest': `${base}/tiles/versions.json`, 'oceanstream:manifest-generated': versions.generated };
await writeFile(new URL('site/assets/data/oceanstream-style.json', root), JSON.stringify(style, null, 2) + '\n');
await writeFile(new URL('output/basemap-refresh.json', root), JSON.stringify({ checked: '2026-11-04', style: `${base}/style.json`, manifest: `${base}/tiles/versions.json`, generated: versions.generated, replacements, source_count: Object.keys(style.sources).length, layer_count: style.layers.length, previous_layer_count: previous.layers.length }, null, 2) + '\n');
console.log(`Validated every PMTiles range and CORS header; refreshed ${replacements.length} archive URLs.`);
