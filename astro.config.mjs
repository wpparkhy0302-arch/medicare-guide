// @ts-check
import { defineConfig } from 'astro/config';
import sitemap from '@astrojs/sitemap';
import { readdirSync } from 'node:fs';

// State pages are indexed only once a hand-verified guide exists in src/data/state-guides/
const verifiedStates = readdirSync('./src/data/state-guides').map((f) => f.replace(/\.json$/, ''));

export default defineConfig({
  site: 'https://medicarecoverinfo.com',
  trailingSlash: 'never',
  integrations: [
    sitemap({
      filter: (page) => !page.includes('/404') && (!page.includes('/states/') || verifiedStates.some((s) => page.endsWith(`/states/${s}`))),
    }),
  ],
});
