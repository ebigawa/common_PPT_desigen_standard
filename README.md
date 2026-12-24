# common_PPT_desigen_standard

**Field Notes × Field Terminal** — a PPT-first design system for slides, decks, posters and visual studies.
Project / repository name: `common_PPT_desigen_standard`. The DSH skill invocation name is **`common-ppt-desigen-standard`** (DSH skill names must be lowercase kebab-case; the project folder keeps the requested `common_PPT_desigen_standard` name).

GitHub: <https://github.com/ebigawa/common_PPT_desigen_standard> (private repository).

![8-page guided example](assets/guided-example-preview.png)

## What this project is

A working design system and a guided workflow for building PowerPoint decks that look like a designed publication, not a stack of default slides.

- **Guided design is the default.** The agent interviews first, writes a design brief, recommends a direction and asks the user to confirm a page-by-page storyboard (with the Morph relay for every page) before building.
- **Every slide must use PowerPoint Morph / 平滑.** The delivered deck is a continuity chain: pages share named native objects (`!!field`, `!!title`, `!!disc`, `!!orbit` in the worked example) that move, scale and change colour. All decks in this repository pass `assets/tools/morph_transition.py --check`.
- **Steel-blue fields are designed, not flat.** Large steel fields layer field colour, ghost typography, cream orbital arcs / stars, grid / halftone and deep-blue slices. Prebuilt fields live in `assets/steel-bg-*.jpg`; the native layered recipe is demonstrated in `assets/guided-example.pptx` page 3.
- **Taste is a gate, not a suggestion.** `references/art-direction.md` defines the content-specific visual proposition, register, colour discipline (no soft yellow + bright steel co-signal), composition variety, on-screen word budget, and anti-template rules. `assets/tools/taste_audit.py` and `morph_continuity.py` catch the hard failures; the agent must still look at the rendered pages.
- **A shared paper / ink / soft-yellow / steel-blue system.** Includes two 8-page templates, a 6-page colour-mode review, an 8-page guided example, a native-GLB + Morph demo, a 6-slide icon system, loading screens and transition frames, plus a web companion starter.
- **Cross-axis spatial opener, still Morph-first.** `assets/slide-space-demo.pptx` shows a minimal x/y cross at lower-left: the Q1 title sits on x, the Q3 main title runs parallel to y; state 2 splays the axes and three staggered `Wipe from top` effects pull the bullets down from x. See `references/spatial-motion.md` for verified angles, GIF and limitations — no Cube/Flip page transitions, no whole-page 3D tilt.
- **Study only, no borrowed artwork.** No game assets, characters, logos or the supplied reference image are distributed. All steel fields, icons, loading screens and the 3D model are original. See `NOTICE.md` and `references/source-index.md`.

## Quick start

1. Read `SKILL.md` for the hard rules, palette, workflow and asset map.
2. For any new or substantially changed deck, read `references/guided-design.md` and `references/art-direction.md`; follow G0–G5 and write a visual proposition before the storyboard.
3. Start from `assets/slide-template.pptx` (A · Field Notes) or `assets/slide-template-endfield.pptx` (B · Field Terminal), or study `assets/guided-example.pptx` for a full guided, four-anchor Morph chain.
4. After building, verify every slide:

```sh
python assets/tools/morph_transition.py --check assets/<your-deck>.pptx
python assets/tools/morph_continuity.py --check assets/<your-deck>.pptx \
    --anchors "!!field,!!title,!!disc,!!orbit"
python assets/tools/taste_audit.py --check assets/<your-deck>.pptx
```

5. Load the `office` skill (if available in your DSH environment), render every page and inspect for overflow, overlap, contrast and font substitution before delivery. Then pass the taste gate in `references/art-direction.md` §8.

## Included examples

| File | What it shows |
| --- | --- |
| `assets/guided-example.pptx` | 8-page worked example of guided design: four questions → brief → storyboard → final deck. Every page has `!!field`, `!!title`, `!!disc` and `!!orbit`; page 3 is a native layered steel field. |
| `assets/guided-example-preview.png` | Contact sheet of the guided example. |
| `assets/mode-examples.pptx` | 6-page colour-mode guide: steel field, bright steel signal, paper + soft yellow, yellow field, trade-offs, title rule. |
| `assets/slide-template.pptx` | 8-page A · Field Notes template. |
| `assets/slide-template-endfield.pptx` | 8-page B · Field Terminal template. |
| `assets/slide-3d-model-demo.pptx` | 3-page native GLB + two-view Morph demo with fallback notes. |
| `assets/slide-animation-demo.pptx` | 3-page named-object Morph demo. |
| `assets/slide-space-demo.pptx` | 2-page cross-axis spatial opener: Q1 title tangent to x, Q3 main title parallel to y; state 2 splays the axes and reveals bullets downward from x (Morph 1.0 s + three staggered Wipe-from-top effects). |
| `references/guided-example.md` | Full sample Q&A, brief, eight-row storyboard, Morph relay table and delivery checks. |

## Repository map

```text
SKILL.md                 main skill instructions and hard rules
NOTICE.md                originality, study-source and licence boundaries
README.md                this overview
references/              guided design, animation/Morph, layout, research and web notes
assets/                  templates, worked examples, previews, icons, backgrounds, fonts, tools
```

New in this revision: `references/art-direction.md`, `assets/tools/morph_continuity.py`, and `assets/tools/taste_audit.py`. They turn the “mechanical pass but wrong flavour” gap into explicit gates: a visual proposition, real anchor roles, colour/animation discipline, composition variety and on-screen text budgets.

Spatial update: `references/spatial-motion.md`, `assets/slide-space-demo.pptx`, `assets/slide-space-demo.gif`, and `assets/tools/build_space_demo.py` + `finish_space_demo.ps1` document and reproduce the cross-axis quadrant opener and the bullets dropping from x.

## Rebuild / verify

Requires Python with `python-pptx`, and desktop PowerPoint for rendering or the native 3D step. See `assets/README.md` for exact commands.

```sh
python assets/tools/build_guided_example.py
python assets/tools/morph_transition.py --check assets/guided-example.pptx
```

## Scope

- Project and repo: `common_PPT_desigen_standard`
- Installed skill name: `common-ppt-desigen-standard`
- Study sources: YHMX and Arknights: Endfield, referenced for method only. The supplied reference key visual is not included, cropped, traced or redistributed.
