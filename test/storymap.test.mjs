import { test } from 'node:test';
import { style as composedStyle } from '../processing/story/map-style.mjs';
import assert from 'node:assert/strict';
import { readFileSync, existsSync } from 'node:fs';
import { createHash } from 'node:crypto';
import { resolve } from 'node:path';
import { fileURLToPath } from 'node:url';

const root = fileURLToPath(new URL('../', import.meta.url));
const read = path => readFileSync(resolve(root, path), 'utf8');
const html = read('dist/index.html');
const configuration = JSON.parse(html.match(/<script type="application\/json" class="storymap-configuration">([\s\S]*?)<\/script>/)[1]);

test('PostDoc builds native chapters in the corrected installation order', () => {
  const chapters = [...html.matchAll(/<section class="storymap-step"[^>]*>([\s\S]*?)<\/section>/g)].map(match => match[1]);
  assert.equal(chapters.length, 3);
  assert.match(chapters[0], /A fixed point in the fjord/);
  assert.match(chapters[1], /data-photo="IMG_8365"/);
  assert.match(chapters[2], /data-photo="IMG_8370"/);
  assert.doesNotMatch(html, /A pause every minute|class="record-section"|&#x3C;section/);
  assert.match(html, /20 minutes by small boat in good weather/);
  assert.match(html, /WBT Mini was losing power and was power-cycled as a workaround/);
});

test('the complete basemap and sparse-survey settings reach the native map', () => {
  const style = JSON.parse(read('site/assets/data/oceanstream-style.json'));
  assert.deepEqual(configuration.style, composedStyle);
  for (const layer of style.layers) assert.ok(configuration.style.layers.find(l => l.id === layer.id), layer.id);
  assert.deepEqual(configuration.basemaps.options.map(b => b.id), ['streets', 'imagery', 'oceanstream']);
  assert.equal(configuration.overlays.length, 1);
  assert.deepEqual(configuration.overlays[0].basemaps, ['streets', 'oceanstream']);
  assert.deepEqual(configuration.basemaps.options.find(b => b.id === 'imagery').layers, ['satellite-esri']);
  assert.equal(configuration.controls.expand, true);
  assert.equal(configuration.style.sources['kartverket-50m'], undefined);
  assert.doesNotMatch(html, /Kartverket 50 m/);
  assert.ok(configuration.style.layers.find(l => l.id === 'depth-labels-shelf'));
  for (const id of ['depth-labels', 'depth-labels-shelf']) {
    const label = configuration.style.layers.find(l => l.id === id);
    assert.equal(label.layout['text-size'], 14);
    assert.ok(configuration.overlays[0].layers.includes(id));
    assert.ok(configuration.style.layers.indexOf(label) > configuration.style.layers.findIndex(l => l.id === 'bathy-hr'));
  }
  assert.equal(style.layers.length, 31);
  assert.equal(Object.keys(style.sources).length, 21);
  assert.deepEqual(configuration.pmtiles.overzoom, ['bathy_hr', 'bathy_gmrt']);
  assert.doesNotMatch(JSON.stringify(style), /bathy_hr-9282870319c3|land_relief-7176f154809c/);
  for (const layer of style.layers) if (layer.source) assert.ok(style.sources[layer.source], layer.id);
});

test('the diagram is inline SVG with animated routes and reduced-motion support', () => {
  const figure = html.match(/<figure class="instrument-diagram">([\s\S]*?)<\/figure>/)[1];
  assert.equal((figure.match(/<svg\b/g) || []).length, 1);
  assert.equal((figure.match(/class="animatedLine(?:Reverse)?"/g) || []).length, 10);
  assert.match(figure, /aria-labelledby=/);
  assert.doesNotMatch(figure, /diagram-toggle|Open full-size diagram|are illustrative|schematic/);
  assert.doesNotMatch(figure, /<img\b|architecture-svg|<\?xml/);
  assert.match(read('site/styles.css'), /prefers-reduced-motion: reduce/);
});

test('built pages retain local assets, anchors, and the same PDF download', () => {
  for (const page of ['index.html', 'article.html']) {
    const markup = read(`dist/${page}`);
    const ids = new Set([...markup.matchAll(/\bid="([^"]+)"/g)].map(m => m[1]));
    for (const [, url] of markup.matchAll(/(?:src|href)="([^"]+)"/g)) {
      if (/^(?:[a-z]+:|\/\/)/i.test(url)) continue;
      if (url.startsWith('#')) { assert.ok(ids.has(url.slice(1)), `${page}: ${url}`); continue; }
      const path = url.split(/[?#]/)[0].replace(/^\//, '');
      assert.ok(existsSync(resolve(root, 'dist', path)), `${page}: missing ${url}`);
    }
  }
  const sha = file => createHash('sha256').update(readFileSync(resolve(root, file))).digest('hex');
  assert.equal(sha('output/pdf/listening-beneath-munkholmen.pdf'), sha('dist/assets/listening-beneath-munkholmen.pdf'));
});
