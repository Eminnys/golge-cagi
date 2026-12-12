# Notes for Claude

- The user is a Turkish beginner, mostly on a phone. Always reply in Turkish, plainly.
- The whole game lives in `index.html`: CSS in a `<style>` block, all JS in one `<script>` block. The JS is block-scoped, so `S`, `B`, `I`, ... are not on `window`. Test tools inject hooks before the line `S=null;renderStart();`.
- Key data objects: `I` (items), `RACES`, `CLASSES`, `PERKS`, `UYUM` (synergies), `BN`, `EV` (events), `TAL` (pet talents), `QUESTS`, `RUNES`, `LEAGUES`, `BOSS`, `SHOP_C`, `SHOP_B`, `SHOP_QM`.
- Pets: `ps` = stage, `pf` = fullness, `gr` = ready-to-grow flag. Size comes from `baseDim(o)`, which reads `I[key].psz[ps]`. Maximum size is 2×2.
- Syntax check: extract the script block, then run `node --check`.
- Testing:
  - `tools/test/bot.py <sefer|rank|daily> <race> <seed> <steps> [rich]` plays full runs through Playwright against a hooked copy of the game (`mkbot.sh`).
  - `mksim.py` and `simhook.js` build the balance simulator; `run2.py N "{}"` measures race win rates.
  - `t*.py` are regression tests.
  - Paths inside the scripts still point at the old cloud workspace, so adjust them before use.
- The game is also published as a claude.ai artifact (`22f9ff9f-eb0a-48b1-b7cd-98e31c841226`, public). Keep GitHub and the artifact in sync.
- Art pipeline: the user generates images with Gemini; `tools/art/collage.py` cuts collages into items with rembg.
- Planned: 3D characters from Tripo3D (GLB) rendered into 2D sprite sheets; a PixiJS battle scene.
