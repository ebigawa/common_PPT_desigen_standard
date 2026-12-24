# 资产与用法

本目录是 **Field Notes × Field Terminal** 统一设计系统的原创资产。A 与 B 共用一套：

- 纸白 `#F5F5F3` / 墨 `#171819` / 软信号黄 `#E9DD3E`（原 `#FFEF00` 仅作高能备选）/ 奶油 `#F3F2E9`；
- **钢蓝** `#50798F` / `#6694AE`（来自用户提供的参考；旧亮钴蓝 `#174FC4` 已停用）；
- 字体角色：Arial Black / Consolas / 微软雅黑（网页用 Anybody / FieldSC / Martian Mono）；
- 几何语法：圆盘、刻度、轨道椭圆、弧线、直线、三角指针、巨型幽灵字。

A 是纸面编辑起点；B 是加载/图标/3D/切换内容的现场终端起点。B 的图标页和样本页使用参考图启发的钢蓝平面图形底（幽灵大字、奶油弧、网格/半调、深蓝切片）。**钢蓝不是纯色块**：大面积钢蓝场必须是一张设计过的构图，至少叠三层（场色 + 幽灵字 + 奶油弧/星 + 网格/半调 + 深蓝切片/叠层）；不能只铺一块 `#50798F`。预置设计场见 `steel-bg-*.jpg`，原生分层做法见 `guided-example.pptx` 第 3 页与 `tools/build_guided_example.py`。**不要**再混入旧 B 的深底霓虹色。

**模式取舍**：钢蓝背景可作为独立选项（参考风 `steel-bg-icons/scope.jpg`、包豪斯通用底 `steel-bg-bauhaus.jpg`），适合严肃/系统/数据版面；**钢蓝场必须设计（不是纯色平涂）**，小面积信号钢蓝可以相对实色；纸白+软信号黄 `#E9DD3E` 适合跳脱/编辑/封面；钢蓝替代信号黄时用更亮的 `#79AAC3`。一页只选一个主色场，钢蓝场与全黄场不并置，亮钢与软黄不同时当信号。详见 `../SKILL.md`、`../references/endfield-study.md` 与 `mode-examples.pptx`。

**标题规则**：主标题独立成立，不写解释型副标题；标题末尾不加句号；需要副标题时只留一句概括（≤20 字/半句），不要把主标题拆成步骤清单。B/A 模板、3D/动效演示与引导式示例已按此改写；A 封面保留一句概括。

**引导式设计**：开始项目先走 `../references/guided-design.md`：向用户问清场景/听众/内容/约束 → 回执设计简报 → 推荐方向 → 确认逐页故事板（含 Morph 接力）→ 再制作。用户明确说“直接做/不用问”才可跳过。完整示例见 `../references/guided-example.md`：四个问题 → 简报 → 逐页故事板 → `guided-example.pptx`。

**味道 / art direction**：先读 `../references/art-direction.md`。A/B 只是语法；必须在故事板前写一条内容专属的**视觉命题**、register 与色彩模式。硬规则：软黄 `#E9DD3E` 与亮钢 `#79AAC3` 不共页当信号；不用荧光笔式高亮；8 页里等宽三栏 ≤1、满宽黑带 ≤1、巨型问号 ≤1、至少 1 页留白；每页单段 ≤50 字（>60 报错）、总量 ≤300；对象级 fade/wipe 默认 0。6 页以上至少一个设计钢蓝场/结构面板（除非用户明确纯纸面）。用小工具 `tools/taste_audit.py --check <file.pptx>` 查硬伤；视觉命题、构图与语体仍要人看。

**全篇平滑（Morph）**：本包所有 `.pptx` 的每一页（含封面、说明页与收尾）都已写入 PowerPoint“平滑/Morph”切换（`p159:morph option="byObject"`，`p14:dur="700"`，带旧版淡出回退）。模板是版式种子：换项目内容时必须用同名原生对象设计连续接力，不能只继承切换设置而把每页换成互不相关的整页位图。用 `tools/morph_transition.py --check <file.pptx>` 检查每页 Morph，再用 `tools/morph_continuity.py --check <file.pptx> --anchors "!!field,!!title,!!disc,!!orbit"` 检查锚点是否真的演同一角色（`!!disc` 不能缩成小章、`!!orbit` 不能是横线、末页不能丢）；两个都通过才算 Morph 完成。详见 `../references/ppt-animation.md`。

**空间感 / 十字骨架**：`slide-space-demo.pptx` 验证了「x/y 十字 + 象限标题 + 要点从 x 落下」的 opener：状态 1 只有十字和两个标题，节标题在 Q1、下缘切 x，主标题在 Q3、竖排平行 y；状态 2 轴线斜交（x −5°、y −12°），页间 Morph 1.0s；状态 2 才出现的 3 条要点**各自**一条 Wipe from top（After Previous，0.42s each），依次从 x 下方擦出。**不要 group 成一条 Wipe**——实测 PowerPoint 365 会把组 Wipe 变成软淡入；逐条才有上边缘切分。全稿这 3 个对象动画占满额度，只放 1 次这样的 opener。`slide-space-demo.gif` 是动画预览，`slide-space-demo-preview.png` 是四态（平铺 / Morph / Wipe / 完成）；完整做法、限制与调试见 `../references/spatial-motion.md`。

本包**不包含** YHMX 的 CC BY-NC 成图，也不包含任何《明日方舟：终末地》游戏原图、Logo、角色、字体、模型、UI 截图或用户提供的参考图。B 的加载屏、图标、3D 模型、分镜与模板均为原创重制。来源、许可与边界见 `../NOTICE.md`。

---

## 文件

### A · Field Notes（纸面档案）

| 文件 | 用途 |
| --- | --- |
| `slide-template.pptx` | **A 8 页 PPT 模板**：封面、主张、三种底（纸/墨/钢蓝）、墨色拆解、读数、海报卡、过程、收尾；全 8 页已设 Morph。 |
| `slide-preview.png` | A 模板 8 页总览。 |
| `slide-animation-demo.pptx` | A Morph 演示：三卡从叠压到扇形展开，第 3 页讲做法；全 3 页已设 Morph（第 2→3 页 `!!sun` 缩为小圆标接力）。 |
| `slide-animation-preview.png` | Morph 演示 3 页预览。 |
| `slide-space-demo.pptx` / `slide-space-demo-preview.png` / `slide-space-demo.gif` | **空间感 opener**：2 页；x/y 十字骨架、Q1 节标题切 x、Q3 主标题平行 y；状态 2 轴线斜交 + 3 条逐条 Wipe from top（3×0.42s）把要点从 x 下拉；Morph 1.0s；PNG 四态、GIF 动画。 |
| `yhmx-tokens.css` | CSS 变量与基础组件；蓝色变量已统一为钢蓝。 |
| `starter-web.html` | 单页网页示例：Hero、三栏、拆开/合拢、钢蓝印样区、读数、页脚。 |
| `starter-web-preview.png` | 网页首屏截图（1440×900）。 |
| `starter-web-plates-preview.png` | 网页“印样/跳脱区”截图。 |
| `fonts/` | Anybody / Martian Mono / FieldSC（Noto Sans SC 子集）WOFF2 与 OFL 授权文本。 |
| `textures/` | 细网点叠加图：`dots-light.png` / `dots-dark.png`。 |

### B · Field Terminal（现场终端）

| 文件 | 用途 |
| --- | --- |
| `slide-template-endfield.pptx` | **B 8 页 PPT 模板**：纸白加载封面、四个动作、钢蓝图标星座、加载解剖、全黄切换（四圆帧）、原生 3D 模型、钢蓝样本边界、全黄 READY 收尾；全 8 页已设 Morph。 |
| `endfield-template-preview.png` | B 模板 8 页总览。 |
| `slide-3d-model-demo.pptx` | **3 页原生 3D 演示**：GLB 两视角 + 能力边界页；全 3 页已设 Morph；需桌面 PowerPoint。 |
| `endfield-3d-preview.png` | 3D 演示 3 页预览。 |
| `endfield-model.png` | 原创 3D 模型的透明静帧（PNG 回退/排版素材）。 |
| `field-terminal.glb` | 原创 3D 模型源文件（2.4 MB），3D 演示使用。 |
| `loading-scene-a.png` / `loading-scene-b.png` | 原创加载屏 / 就绪屏（1600×900），用于第 4 页加载解剖与第 5 页切换帧。 |
| `scene-circle-a/b/c/d.png` | 切换四圆帧：场景 A / 遮罩 / 块状故障 / 场景 B HUD；带奶油环、透明角。 |
| `transition-frames-preview.png` | 四圆帧预览。 |
| `steel-bg-icons.jpg` / `steel-bg-scope.jpg` | 参考图启发的钢蓝平面图形底（原创；幽灵字、奶油弧、网格/半调、深蓝切片与星形）。 |
| `steel-bg-bauhaus.jpg` | 通用钢蓝背景选项（原创包豪斯/平直几何：网格、奶油弧、深蓝块面；无文字/无模型）。 |
| `mode-examples.pptx` / `mode-examples-preview.png` | 6 页模式例图：钢蓝场、亮钢替代信号黄、纸白软黄、软黄场、配色取舍、标题规则。 |
| `guided-example.pptx` / `guided-example-preview.png` | **8 页引导式示例**：G1–G3 引导页、原生分层设计的钢蓝场、图标、软黄换场、3D、边界与 READY；全页 Morph 且每页带 `!!field` / `!!title` / `!!disc` / `!!orbit` 连续对象。 |
| `loading-arc.png` / `loading-ring.png` | 68% 钢蓝加载弧 / 100% 完整钢蓝环；供重建/自定义。 |
| `endfield-icons/` | **24 个原创图标**：`<name>.png`（白）、`<name>-yellow.png`（黄）、`<name>-ink.png`（墨）、`svg/<name>.svg`；192px，48 网格、2.4 描边。 |
| `endfield-icons-preview.png` | 图标总览（白版；黄/墨版见目录）。 |

### 工具脚本

| 文件 | 用途 |
| --- | --- |
| `tools/b_common.py` | B 方向共享助手：色板、字体、圆盘/刻度/模型舞台、加载弧、编号徽章、页眉页脚。 |
| `tools/morph_transition.py` | **全篇平滑工具**：`--apply` 给每页写入/更新 Morph（可重复），`--check` 逐页审计并列出 option/时长；非全页 Morph 时非零退出。也是 `apply_morph_all(prs)` 的导入源。 |
| `tools/morph_continuity.py` | **锚点语义检查**：同名锚点是否每页都在、类型一致、`!!disc` 面积/比例、`!!orbit` 是否为椭圆、`!!field` 是否满版；抓“为通过检查而命名”的假连续链。 |
| `tools/taste_audit.py` | **taste 硬伤检查**：软黄+亮钢共信号、对象级 fade/wipe 数量、单段 >60 字与上屏密度；输出逐页统计。 |
| `tools/build_pptx.py` | 生成 A 模板 `slide-template.pptx`（保存前自动 `apply_morph_all`）。 |
| `tools/build_animation_demo.py` | 生成 A 动效 `slide-animation-demo.pptx`（全 3 页 Morph；`!!sun` 跨到说明页）。 |
| `tools/build_space_demo.py` / `tools/finish_space_demo.ps1` | 生成/完成 2 页空间感 opener：x/y 矩形轴、象限标题、Morph 1.0s、三条逐条 Wipe from top（0.42s each）。 |
| `tools/build_endfield_pptx.py` | 生成 B 模板 `slide-template-endfield.pptx`（保存前自动逐页设 Morph）。 |
| `tools/build_endfield_3d_demo.py` | 生成 B 3D 基础版式 `tools/slide-3d-model-demo-base.pptx`（全 3 页预置 Morph）。 |
| `tools/finish_3d_demo.ps1` | 用桌面 PowerPoint COM 插入 `field-terminal.glb`、旋转第 2 页、对**所有页**设 Morph，输出 `slide-3d-model-demo.pptx`。 |
| `tools/build_endfield_icons.mjs` | 重新导出 24 图标的白/黄/墨 PNG 与 SVG（Node + `playwright-core` + Chrome）。 |
| `tools/build_loading_scenes.py` | 生成 `scene-source.pptx`（原创加载/就绪屏的版式源）；需用 PowerPoint 导出 1600×900 PNG。 |
| `tools/make_scene_circles.py` | 从 `loading-scene-a/b.png` 生成切换四圆帧和预览。 |
| `tools/make_steel_bg.py` | 生成两张钢蓝参考风背景（PNG；仓库内使用压缩后的 JPG）。 |
| `tools/make_bauhaus_bg.py` | 生成通用钢蓝包豪斯背景 `steel-bg-bauhaus.jpg`。 |
| `tools/build_mode_examples.py` | 生成 6 页模式例图 `mode-examples.pptx`（钢蓝场 / 亮钢替代 / 软黄 / 软黄场 / 取舍 / 标题规则）。 |
| `tools/build_guided_example.py` | 生成 8 页引导式示例 `guided-example.pptx`：含原生分层钢蓝场、四锚点 Morph 链与全页 Morph。 |

> 重建 B 的加载/切换资产需要桌面 PowerPoint：先 `build_loading_scenes.py` → 导出 `loading-scene-a.png` / `loading-scene-b.png` → `make_scene_circles.py`。重建 3D 演示需要 `build_endfield_3d_demo.py` 后运行 `finish_3d_demo.ps1`。模板的讲者备注保留了每页的研究依据与边界。

---

## 字体

- **PPT（A 与 B）**：Arial Black（英文展示/数字）、Consolas（标签/编号）、微软雅黑（中文）；未安装网页字体时也使用这套系统字体。B 不再默认使用 Bahnschrift。
- **网页**：`yhmx-tokens.css` 通过 `@font-face` 引用 `./fonts/`；保留目录结构即可。
- 游戏内字体（Bender / Novecento 等）**未包含**，不要未确认许可就取用；`fonts/` 内 OFL 字体的授权文本请保留。

---

## 重新生成 PPT

```sh
# 在装有 python-pptx 的 Python 中
python assets/tools/build_pptx.py
python assets/tools/build_animation_demo.py
python assets/tools/build_endfield_pptx.py
python assets/tools/build_endfield_3d_demo.py
pwsh -File assets/tools/finish_3d_demo.ps1
python assets/tools/build_guided_example.py
python assets/tools/build_space_demo.py
pwsh -File assets/tools/finish_space_demo.ps1
python assets/tools/morph_transition.py --apply --duration 1000 assets/slide-space-demo.pptx
```

- A、B 模板脚本会直接覆盖对应 `.pptx`；改完必须用 PowerPoint 逐页渲染 1600×900，检查溢出、重叠、断行、字体替换与对比度。B 的钢蓝页尤其检查小字号可读性。
- 3D 演示需桌面 PowerPoint；`finish_3d_demo.ps1` 会输出 `slide-3d-model-demo.pptx` 并逐页设置 `EntryEffect=3954`（Morph）。
- 生成/修改后先检查：`python assets/tools/morph_transition.py --check assets/slide-template.pptx assets/slide-template-endfield.pptx assets/slide-animation-demo.pptx assets/slide-3d-model-demo.pptx assets/mode-examples.pptx assets/guided-example.pptx`。应该每份都 `PASS`、每页 `OK morph [byObject, 700 ms]`；再在 PowerPoint 逐页放映看连续接力。引导式示例的 `!!field` / `!!title` / `!!disc` / `!!orbit` 四锚点每页都齐全，可作为新 deck 的命名参考。
- 空间感演示另查：`python assets/tools/morph_transition.py --check assets/slide-space-demo.pptx` 应为 2/2 Morph（1.0s）；`python assets/tools/morph_continuity.py --check assets/slide-space-demo.pptx --anchors "!!x,!!y,!!section,!!main,!!origin"` 应为 PASS；`python assets/tools/taste_audit.py --check assets/slide-space-demo.pptx --max-slide-animations 3` 应数到 3 个对象动画（三条逐条 Wipe，全稿额度 3）。`bullet_1..3` 是状态 2 的入场对象（只在第 2 页），不要拿它们做连续锚点。在 PowerPoint 里逐帧看：Morph 期间无要点，Wipe 开始后 01→02→03 依次向下出现；每条的**上半截**先出现（若是整条发灰，说明误用了 group Wipe）。
- 对真实交付件再加两道闸：`python assets/tools/morph_continuity.py --check <交付.pptx> --anchors "!!field,!!title,!!disc,!!orbit"` 与 `python assets/tools/taste_audit.py --check <交付.pptx>`。模板和模式例图没有完整四锚点链，它们是语法参考，不能原样当交付；请按 `guided-example.pptx` 的方法命名并设计自己的链。两个检查都通过后再过 `../references/art-direction.md` 第 8 节 taste gate。
- 资产与示例的图片是原创或由本包脚本生成；不包含用户参考图。

---

## 在项目中使用

1. **先引导用户**：按 `../references/guided-design.md` 问清场景/听众/内容/约束，回执设计简报、推荐 A/B/混合，加一条**视觉命题与 register**（见 `../references/art-direction.md`），确认逐页故事板、上屏预算及 Morph 接力后再制作；用户明确授权免问才跳过。
2. **选起点**：研究/编辑/纸面 → A；加载/图标/切换/3D/发布 → B。共享同一配色与几何，可在同一 deck 内切换页面模式，但保持色板、字体、刻度/编号、页眉页脚一致。
3. **PPT**：复制对应模板另存；按新的视觉命题重组页面任务（**不要逐页照搬模板**）；上屏只留主张/证据/标签，解释进备注；接力对象用同名原生形状/文本并整组处理，不要每页换整张位图。全页设 Morph，保留 16:9、页边与字号对比；逐页渲染检查并运行 `morph_transition.py --check`、`morph_continuity.py --check`、`taste_audit.py --check` 与 taste gate。
4. **加载/切换**：B 的加载页是“场景 + 极简 HUD + 68% 示意进度”；切换页是“场景 A → 遮罩 → 故障 → 场景 B”四圆帧 + 三种实现。页间**一律平滑 Morph**，用同名色块/圆形/状态对象接力；Wipe/故障/序列帧只作对象级辅助或视频。不要伪造真实进度或把每页都做成加载屏。
5. **3D**：桌面 PowerPoint 用原生 GLB + 同名两视角 Morph，全篇每页仍设平滑；复杂运动预渲染；Web/PDF/旧版保留 PNG 回退。详见 `../references/ppt-models.md`。
6. **网页（可选）**：复制 `yhmx-tokens.css`、`fonts/`、`starter-web.html`；钢蓝变量为 `--yh-cobalt` / `--yh-poster-blue`（已指向 `#50798f`）与 `--yh-steel-lt:#6694ae`。结构参考 `../references/web-playbook.md`。

---

## 许可与替换

- 本 skill 的代码、CSS、PPT 生成脚本、原创几何/排版、原创图标/模型/加载屏与模板可按 MIT 方式复用；字体按各自许可（OFL / 系统字体）。
- A 方向灵感来自 YHMX（代码 MIT，原创视觉/文档 CC BY-NC 4.0）。公开作品直接复用 YHMX 的具体素材时需遵守 CC BY-NC 并署名；商业作品请换用自己的素材，不要用 YHMX 名称/标志作为品牌。
- B 方向基于对本地安装的《明日方舟：终末地》的研究；游戏及其美术、Logo、角色、UI、字体、模型版权归 Hypergryph 及各自权利人。**本包不包含任何游戏素材**；不要将解包素材或官方字体随作品分发。用于商业项目时，请使用原创或已获授权的资产，只借鉴方法。
- 用户提供的 Endfield 主视觉仅用于选择蓝色与平面风格参考；其角色、Logo、成图与版式不被复制或分发。B 的钢蓝背景由本包 `make_steel_bg.py` 原创生成。
- B 的原创部分（加载/就绪屏、24 个图标、GLB/模型渲染、切换圆帧、钢蓝背景、模板与 demo）均为本 skill 新作，不暗示 Hypergryph 的认可或合作。
