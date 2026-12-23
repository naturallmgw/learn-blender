import { defineConfig } from 'astro/config';
import mdx from '@astrojs/mdx';

// GitHub Pages serves the site at https://<user>.github.io/<repository>/
// If the repository gets another name, change base to match it.
export default defineConfig({
  site: 'https://naturallmgw.github.io',
  base: '/learn-blender',
  trailingSlash: 'always',
  integrations: [mdx()],
  markdown: {
    shikiConfig: {
      themes: { light: 'github-light', dark: 'github-dark-dimmed' },
      defaultColor: false,
      // Lines like '# check: ...' are assertions for tools/check.py; readers don't need to see them.
      transformers: [{
        name: 'hide-check-lines',
        preprocess(code) { return code.split('\n').filter((l) => !/^\s*# check:/.test(l)).join('\n'); },
      }],
    },
  },
});
