import { style, basemaps, overlays } from './processing/story/map-style.mjs';

export default {
  baseDir: '.',
  base: process.env.STORY_BASE || '/',
  contentPath: './site/content',
  outputPath: './dist',
  directories: { layouts: './site/layouts', includes: './site/includes', vitePublic: './site/public' },
  apidocs: false,
  pwa: { enabled: false },
  pagefind: { enabled: false },
  llms: { enabled: false },
  markdown: { options: { gfmHeadingId: { prefix: '' } } },
  vite: { server: { host: '127.0.0.1', port: 5194, strictPort: true } },
  appSettings: { name: 'OceanStream' },
  storymap: {
    style, basemaps, overlays,
    pmtiles: { overzoom: ['bathy_hr', 'bathy_gmrt'] },
    popups: { 'munkholmen-buoy': 'Munkholmen buoy\n63.4575° N, 10.3722° E\nNominal mooring position' }
  }
};
