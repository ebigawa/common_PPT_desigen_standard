# Notice

This skill was written by studying **YHMX · Field Terminal** (`https://github.com/Yhmx6/YHMX`), snapshot v3.0.1 / commit `bf35653` (December 2026), with the project checked out at `D:\终末地模型、美术`.

Source licensing, as stated by the source project:

- Original **code, shaders, procedural geometry, tools and tests**: MIT. See the source `LICENSE`.
- Original **visual assets and standalone editorial content**: CC BY-NC 4.0. For noncommercial reuse, credit YHMX and the source, link the license, and indicate changes; commercial use needs separate permission.
- **YHMX name and logo**: used to identify the original project; no trademark or endorsement rights are granted.

What this skill contains:

- A fresh extraction of the visual language (principles, palette, typographic roles, layout rules, motion curves, 3D techniques). It does **not** include YHMX's wordmark, passes/badges, posters, scene renders, screenshots, 3D models or other CC BY-NC artwork.
- The CSS tokens, starter page, PPT templates (including their original geometric illustrations), textures, loading screens, steel-blue backgrounds and build scripts are newly authored. They are provided under MIT for reuse. Attribution to the YHMX inspiration is appreciated but does not imply endorsement.
- The output palette keeps YHMX's paper/ink/signal-yellow system but retunes the blue accent to steel blue **#50798F / #6694AE** (supplied by the user). The original YHMX cobalt `#174FC4` is no longer used as an output token.
- The fonts in `assets/fonts/` (Anybody, Martian Mono, and the Noto Sans SC subset named FieldSC) are redistributed under the **SIL Open Font License 1.1**; the license texts travel with them. Do not relicense the fonts.

If you reuse any *actual* YHMX visual assets or editorial prose in your own work (rather than the methods in this skill), follow the CC BY-NC 4.0 terms and the source NOTICE. For a commercial site or deck, use your own imagery, models, brand and copy.

---

## Arknights: Endfield study (B direction — Field Terminal)

This skill also studies the UI, iconography, loading screens and transitions of **Arknights: Endfield / 明日方舟：终末地** from a locally installed PC client (`Endfield_Data/StreamingAssets`, VFS `codeVersion 5`). The extraction was performed locally for learning only, using the open-source EndfieldStudio / AnimeStudio tooling. **No game assets are distributed with this skill.**

- **Copyright**: the game, its artwork, logos, characters, UI images, icons, loading scenes, fonts, audio and 3D models belong to Hypergryph and their respective rights holders. Nothing in this skill grants a licence to reuse them. Names are used only to describe the study source; this skill is not affiliated with or endorsed by Hypergryph.
- **What was taken**: methods and observations only — e.g. loading screens with a minimal HUD, white icon systems with a single active colour, contextual loading backgrounds, sprite-sequence loading masks, screen-capture/glitch transitions, and their general implementation patterns. These are documented in `references/endfield-study.md`.
- **What is original here**: the Field Terminal loading / ready screens (`loading-scene-a.png`, `loading-scene-b.png`), the 24 icons in `assets/endfield-icons/` (white / yellow / ink), the original GLB/model renders (`field-terminal.glb`, `endfield-model.png`), the circular transition frames (`scene-circle-*.png`), the designed steel-blue graphic fields (`steel-bg-icons.jpg`, `steel-bg-scope.jpg`, `steel-bg-bauhaus.jpg`), the native layered steel field in `guided-example.pptx`, the unified B template (`slide-template-endfield.pptx`), the guided example (`guided-example.pptx`), the cross-axis spatial opener (`slide-space-demo.pptx`, preview/GIF), and the demo decks/build scripts. They are newly authored for this skill and may be reused under the same MIT terms as the other original skill assets. Attribution to the study inspiration is appreciated and does not imply endorsement.
- **Reference image supplied by the user**: the official Endfield key visual shared for feedback was used only to select the steel-blue palette (#50798F / #6694AE) and study the flat graphic language (muted blue field, ghost typography, cream orbital arcs, grid/halftone, angular panels). It is **not** included, cropped, traced, or redistributed; no characters, logos, or official graphics were copied. The steel-blue backgrounds in this package are original procedural compositions.
- **Fonts**: the game's initial UI bundles contain font assets (e.g. Jovanny Lemonad Bender, Novecento Wide) which are **not** included here; their licences must be checked separately. The PPT templates use system-safe fonts (Arial Black, Consolas, Microsoft YaHei); the web companion uses the OFL fonts listed above.
- **If you have the game installed**: you may unpack locally for personal study, but do not redistribute the extracted images, fonts, models or UI. For any public or commercial work, commission or create original assets, and only reuse the design methods.

--- 

## Tools & references

- YHMX · Field Terminal: https://github.com/Yhmx6/YHMX (MIT code; CC BY-NC 4.0 original visual/editorial assets; brand not licensed).
- EndfieldStudio: https://github.com/EIHRTeam/EndfieldStudio (local extraction tooling; not bundled).
- AnimeStudio: https://github.com/Escartem/AnimeStudio.
- PowerPoint 3D models: Microsoft Learn `Shapes.Add3DModel`, Microsoft Support "Get creative with 3D models".
