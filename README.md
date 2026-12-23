# Turntable

A Blender course from zero: the interface, modelling, modifiers and sculpting, UVs and texturing, materials, lighting and rendering, rigging, animation, physics, Geometry Nodes, game assets for Unity and Unreal Engine, Python, and three capstone projects.

Live: https://naturallmgw.github.io/learn-blender/

- Built with Astro and MDX; deployed to GitHub Pages by `.github/workflows/deploy.yml` on every push to `main`.
- Lessons ("shots") are `src/pages/lessons/*.mdx`; the course plan is `src/data/curriculum.js`.
- `python3 tools/check.py` runs every lesson's Python scripts in real Blender (the `bpy` module from PyPI, set with `BPY_PYTHON`), and checks figures, quizzes, node graphs and videos.
- Figures are drawn by the scripts in `tools/figs/` into `src/figs/`.
- Progress ("Mark shot complete") is kept in the browser under `bl-done` and synced to an NLM Learn account by https://naturallmgw.github.io/sync.js.
