import { mkdir, readFile, writeFile, cp } from 'node:fs/promises';
import { fileURLToPath } from 'node:url';
import path from 'node:path';

const root = fileURLToPath(new URL('../../', import.meta.url));
const site = path.join(root, 'site');
await mkdir(path.join(site, 'public'), { recursive: true });
await mkdir(path.join(site, 'includes'), { recursive: true });
// Keep the illustration's generated SVG as the only artwork source.
const svg = (await readFile(path.join(site, 'assets/illustrations/munkholmen-edge-to-cloud.svg'), 'utf8'))
  .replace(/<\?xml[^>]*\?>\s*/, '');
await writeFile(path.join(site, 'includes/munkholmen-diagram.ejs'), svg);
await cp(path.join(site, 'assets'), path.join(site, 'public/assets'), { recursive: true });
await cp(path.join(site, 'article.html'), path.join(site, 'public/article.html'));
await cp(path.join(site, 'styles.css'), path.join(site, 'public/styles.css'));
console.log('Prepared PostDoc assets and inline SVG.');
