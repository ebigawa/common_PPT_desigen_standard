---
name: common-ppt-desigen-standard
description: "PPT-first unified design system for slides, decks, posters and visual studies: YHMX paper/ink/print cartography + an Endfield-inspired Field Terminal direction, sharing one paper/ink/signal-yellow/steel-blue palette (#50798F / #6694AE) and one circle/dial/tick/orbit/triangle geometry grammar. Use for PPT/幻灯片 (first priority), 作品集, 海报, 数据页, 游戏/科技发布, 终末地风格, YHMX 风格, HUD/加载/切换, 图标系统, native 3D models in PowerPoint. Guided design is the default: interview the user before building, confirm a page-by-page storyboard, then produce. Morph-first hard rule: every slide of a delivered PPT must use PowerPoint Morph/平滑 and be designed as a name-stable, morph-compatible continuity chain. Steel-blue fields must be designed compositions (ghost type, cream arcs, grid/halftone, deep slices) and never flat solid fills. Taste-gated: a content-specific visual proposition, register-aware copy (user-requested jokes allowed), colour discipline (no soft-yellow + bright-steel co-signal, no yellow highlighter), composition variety, on-screen word budgets, real anchor roles (no tiny disc or line as fake continuity) and restrained object animation (Morph is the main motion). Includes two 8-page templates, a worked 8-page guided example with a four-anchor Morph chain, a verified cross-axis spatial opener (x/y quadrants, section title tangent to x, main title parallel to y, bullets drop from x via three staggered Wipe-from-top effects after Morph), Morph and native-GLB demos with all-slide Morph settings, an original 24-icon set, loading study, 3D reference, taste/continuity audit tools and a web companion starter. Study only: never bundle or copy game or YHMX artwork, logos, fonts, characters, UI or models; the supplied Endfield reference image is style reference only."
---

# Field Notes × Field Terminal — 统一设计系统（PPT 优先）

这是一套**以 PPT 为第一交付物**的视觉系统。A 与 B 不再是两套互相冲突的视觉语言，而是同一套系统的两个起点。使用本 skill 前先记住两条硬规则：**默认先引导用户做设计决策，确认逐页故事板后再制作；交付的每一页都必须使用 PowerPoint“平滑（Morph）”切换，版面也必须按 Morph 连续性来设计。**

- **A · Field Notes / 纸面档案**：纸白、墨、信号黄、编辑式大标题、制图/仪表几何、旋转海报与墨色拆解页。适合研究汇报、作品集、工业/测绘/编辑气质。
- **B · Field Terminal / 现场终端**：同样的纸白/墨/信号黄 + **钢蓝 `#50798F` / `#6694AE`**；保留加载屏、图标系统、切换、原生 3D 等 Endfield 研究内容，但改成统一配色、干净海报式构图，并使用参考图启发的**钢蓝平面图形底**（幽灵大字、奶油轨道弧、网格/半调、深蓝切片）。适合游戏/科技/产品发布、需要状态感与强视觉开场的 deck。

两套模板共享一套色板、字体层级和几何语法；**不要**再使用旧 B 的深底霓虹色（亮黄 `#FFF100`、红 `#FF4C4F`、青 `#00C2ED`、绿 `#0ACB60`、橙 `#FF6A00`），也不要把 A 的亮钴蓝 `#174FC4` 与钢蓝混用。可以按内容从 A 或 B 起稿，在保持同一套规则的前提下混用页面；不要再把 A/B 当成两个品牌。

学来源的方法，不搬来源的素材与品牌。游戏、YHMX、用户提供的参考图均不在交付物中分发。

## 先判定交付物

- **PPT / .pptx（默认）**：先选起点——A 用 `assets/slide-template.pptx`，B 用 `assets/slide-template-endfield.pptx`；需要参考“引导式设计 + 设计过的钢蓝场 + 全篇 Morph 连续链”的完整样例时看 `assets/guided-example.pptx` / `references/guided-example.md`。生成或修改前先加载本环境的 `office` skill，用 python-pptx，并逐页渲染检查。
- **先做引导式设计**：任何新建或大改 PPT 的任务，都先读 `references/guided-design.md`，按其中 G0–G5 向用户提问、回执设计简报、确认方向与逐页故事板后再开工。用户明确说“直接做 / 不用问”时才可跳过确认，并要说明所用默认值。**每次还要读 `references/art-direction.md`**：在故事板前定下内容专属的**视觉命题**、语体与色彩模式；没有通过 taste gate 的 deck 不算完成。
- **PPT 动效 / 3D / 空间感**：先读 `references/ppt-animation.md`、`references/spatial-motion.md` 与 `references/ppt-models.md`；用 `assets/slide-animation-demo.pptx`、`assets/slide-3d-model-demo.pptx`、`assets/slide-space-demo.pptx` 起步。两套演示和两套模板现已逐页设置 Morph；3D 演示含原生 GLB 与两视角 Morph；`slide-space-demo` 验证了「x/y 十字骨架 + 象限标题 + 要点从 x 落下」的空间 opener（Morph 1.0s + 三条逐条 Wipe from top；不是 Cube/Flip 页间转场）。
- **网页（可选伴页）**：只有用户明确要网页/交互原型时才做。读 `references/web-playbook.md`，用 `assets/yhmx-tokens.css` 与 `assets/starter-web.html`。网页的蓝色也统一为钢蓝。
- **研究/依据**：A → `references/design-language.md`、`geometry-color.md`；B → `references/endfield-study.md`；3D → `references/ppt-models.md`、`three-d.md`；来源路径 → `references/source-index.md`。

## 引导式设计（默认工作模式）

**先问后做，不是可选礼貌。** 除非用户明确授权“不用问、直接做”，新建或大改 PPT 都要先完成引导：用最少的问题拿到场景、听众、内容基础与硬约束，再推荐方向，再确认逐页故事板。没有确认故事板之前，不要生成正式页面。

1. **开场与探索轮**：用一句话说明会先问几件事；第一轮最多 4 问，覆盖“场合与目标 / 听众与想要的改变 / 内容成熟度与素材 / 页数、时长、语言、品牌等硬约束”。有交互提问工具（如 `ask_user_question`）时，把同轮问题打包成一次调用；每题给 2–4 个具体选项，推荐项放第一并注明理由，保留“其他 / 你决定”。
2. **回执再推荐**：把回答压成 3–5 行【设计简报】（主题与一句话主张、用途与听众、内容基础、硬约束、默认假设）。然后给出 2–3 个设计方向：A 纸面档案 / B 现场终端 / A×B 混合；说明推荐哪一个及原因，不要只抛术语。
3. **逐页故事板（确认门）**：agent 自己起草，不要等用户从白纸写。建议表格列为：`页｜角色与主标题｜核心内容/证据｜主视觉与版式｜Morph 接力`。第 2 页起每页必须写清“上一页哪个命名对象 → 本页如何变化”，形成连续链。请用户确认或直接说“第几页改成什么”；确认后再制作。
4. **制作中只问阻塞项**：缺数据、缺素材、互相冲突的改动才发问；给两个具体方案和代价，不要让用户做审美填空题。用户说“你决定 / 都行”后按默认推进，不再重复问；用户跳过的问题用推荐默认并标注假设，不追问。
5. **交付回访**：说明选用路线、默认假设、已验证项与限制，最后问一次具体修改意见（内容取舍 / 叙事节奏 / 视觉风格 / 平滑接力 / 无需修改）。

**默认路径约 3 轮：** 探索问题 → 方向与故事板确认 → 交付回访。需求 brief 很完整时可压缩第一轮；用户明确授权免问时可跳过访谈，但仍要一句话说明你的简报与假设。完整问题库、故事板模板、可复制话术、反模式见 `references/guided-design.md`。

## 关键约束

1. **一套系统，两种起点**。共享色板、字体和几何；A 以纸面编辑为主，B 以状态/加载/图标/3D 内容为主。一份 deck 内可以切换页面模式，但颜色、字体、刻度/圆盘、编号与页眉页脚必须保持同一套；不要再做“前半纸面、后半霓虹终端”。
2. **配色（硬）**：
   - 纸白 `#F5F5F3`、墨 `#171819`、**软信号黄 `#E9DD3E`**（整版黄场同值；原 `#FFEF00` 仅作高能备选/参考）、奶油 `#F3F2E9`。
   - 钢蓝：主 `#50798F`、浅 `#6694AE`（来自用户提供的参考图；旧稿的亮钴蓝 `#174FC4` 停用）；**替代信号黄时提亮到 `#79AAC3`**。
   - 颜色角色：纸/墨负责结构与阅读；信号黄只标记当前项、关键动作、定位点；钢蓝最多做**一个**大色场（B 的图标页/样本页）或小面积轨道/指针/进度/弧线；同一页不要同时出现多个蓝。A 的其它专色（橙、青、黄绿）只在有语义时少量出现；B 内容页不再使用荧光多色。
   - **钢蓝不是纯色块（硬）**：大面积钢蓝场必须是一张**设计过的平面构图**——底层场色 + 至少三层图形（低对比幽灵大字、奶油轨道弧/星、细网格/半调、深蓝切片/叠层）；不能只铺一个 `#50798F` 矩形或圆。小面积信号/指针/进度可用相对实色，但不能整页只有一块纯钢蓝。预置设计场见 `assets/steel-bg-*.jpg`；原生分层做法见 `assets/guided-example.pptx` 第 3 页与 `build_guided_example.py`。背景不能压过正文，也不使用官方角色、Logo、原图或素材。
   - **双信号与黄色纪律（硬）**：`#79AAC3`（亮钢信号）与 `#E9DD3E`（软黄）**不能在同一页同时当信号 / 强调色**；纸黄模式里钢蓝只能是结构色 `#50798F` / `#6694AE`。黄色不做荧光笔式文字高亮，不做“每栏顶上一条黄条 + 行内黄底 + 黄圆章 + 黄问号”的叠加。全黄场只给短海报页：8 页里最多 2 页、不连续、不是正文页。6 页以上的 deck 除非用户明确要纯纸面，至少安排 **1 个设计过的钢蓝场或钢蓝结构面板**（不能只让钢蓝以小标签出现）。
3. **字体角色**：PPT 两套模板统一用 **Arial Black**（英文展示/数字）/ **Consolas**（标签、编号）/ **微软雅黑**（中文）；正文用 Arial / 微软雅黑。网页可用 Anybody / FieldSC / Martian Mono（`assets/fonts/`）。游戏内字体不随包，不要未确认许可就取用；不要再把 Bahnschrift 当 B 的默认展示字体。
4. **几何与构图**：共享“圆盘、刻度、轨道椭圆、弧线、直线、三角指针、巨型幽灵字”语法。每页只选**一个几何主角**。A 保留编辑式版面、巨型字、旋转海报/墨色拆解；B 去掉卡片堆叠和切角票券，改用圆盘、圆形帧、刻度环、指针、单条墨色总结带；B 的加载解剖 = 一张完整加载屏 + 编号标注，不做多卡片拼贴。
5. **尺度与留白**：每页至少一组“巨大标题/数字 vs 极小等宽标签”。A 正文约 16–20pt；B 正文约 9–13pt，HUD 标签 6–9pt。保护留白，不用装饰填满；8 页里至少 1 页是留白 / 单句收束的“静页”。
6. **全篇平滑（Morph）强制（硬）**：任何交付的 PPT，**每一页（含封面与收尾）都必须设置为 PowerPoint“平滑 / Morph”切换**，默认按对象（byObject）约 0.7s；不能用淡出、擦除、推入、随机转场或两页硬切替代页间过渡。**版面必须按 Morph 兼容来设计**：制作前先规划连续链，每对相邻页至少有同名、同类型、可连续补间的视觉主角或锚点；用同一组原生形状/文本/图表的位置、大小、旋转、颜色或层级变化接力下一状态，不是每页另起一张。**锚点必须演同一个角色**：`!!field` 满版场、`!!title` 真正主标题、`!!disc` 主要圆盘、`!!orbit` 椭圆轨道，不能缩成小章/横线/末页消失，也不能让更大的无名 hero 抢走标题。要变色的大色场用命名一致的原生大形状，不要靠换整页位图或只换背景；照片/位图只能当稳定锚点或交叉淡入，不能指望像素变形。不要依赖 SmartArt 转换、图表类型切换等不确定行为；字体家族/字重突变通常只淡切。逐页静态必须成立，动画不承载唯一信息。生成后用 `assets/tools/morph_transition.py --check` 确认每页 `p159:morph`，再用 `assets/tools/morph_continuity.py --check` 确认锚点语义（防止用名字凑检查）；并在目标 PowerPoint 2019/365（含 Microsoft 365）放映；旧版、WPS、Keynote、Google Slides 可能回退为淡出，要提供静态 PDF 并说明限制。细则见 `references/ppt-animation.md`。
7. **3D 模型**：原生 GLB 可插入（插入 → 3D 模型 → 此设备），编辑时可旋转，放映时用两页 Named Object + Morph（已验证 Morph 被识别为 EntryEffect=3954）；复杂运动/材质用预渲染 MP4；始终保留 PNG 静帧回退。Web/PDF/旧版不保证播放 3D 动画。详见 `ppt-models.md`。
8. **内容优先**：一页一个主动作；标题 4–10 字或一句判断；正文 ≤3 条、每条 ≤2 行；数字给单位/来源；不用感叹号、emoji、空泛热词、假数据。加载进度不要伪造为真实，模板里的 68%/100% 是示意状态，可替换。**上屏有预算**：单段可见文字 ≤50 字（>60 字报错），每页可见文字 120–220 字最佳、≤300（参考文献/附录页除外）；解释、背景、推导进讲者备注，上屏只留主张、证据、标签；正文里不堆 `[1][2][3]`，引用只留一条安静来源行。**标题独立成立，不写解释型副标题；标题末尾不加句号**；需要副标题时只留一句概括（≤20 字/半句），不要把主标题拆成步骤。当前 B 模板已按此处理，A 的封面副标题保留为一句概括。**语体/register 必须匹配场合**：课堂/答辩默认用判断句，默认不用 `？！`、网络热词、巨型问号或口号替论证；提问最多留 1 个（用户明确要整活/玩梗时例外，尊重用户）。
9. **节奏**：A 约 2–3 页跳脱（墨色拆解、海报卡、收尾）；B 以选中样张为节奏：纸白封面 → 纸白四动作 → 钢蓝图标 → 纸白加载解剖 → 全黄切换 → 纸白 3D → 钢蓝样本边界 → 全黄 READY。不要连续两页都满版重色。节奏也按平滑连续性编排：每次换底/跳脱应从前一页的几何主角或色场生长出来，而不是无关联的硬切。
10. **边界（硬）**：A 参考 YHMX；B 参考本机《明日方舟：终末地》的界面/加载/图标/切换研究；用户提供的 Endfield 主视觉仅作蓝色与平面语言参考。**不打包、不重绘、不冒充**任何游戏原图、Logo、角色、UI 截图、字体、模型、加载图；不打包 YHMX 的 CC BY-NC 成图/品牌；不暗示官方合作或授权。商用请使用自有或已授权素材。
11. **去装饰**：不要为了“跳”而堆旋转、切角、叠加卡片、随机几何；每个圆/线/三角都要有功能或尺度作用（刻度=进度、椭圆=轨道、三角=指针、弧=加载）。B 方向的强海报感来自尺度、对比、留白与一个明确主角，而不是多色拼贴。
12. **美术方向 / taste gate（硬）**：在 A/B/混合路线之外，先写一条**内容专属的视觉命题**（内容 → 图形机制），例如“时限研究 → 倒计时表盘 / 工时账本”，并在 ≥3 页真正变奏；不要把“纸点 + 黄条 + 大黑字 + 三栏 + 黑带 + 黑圆问号”当默认菜单。8 页里：等宽三栏 ≤1 页、满宽黑带 ≤1 条、巨型问号 ≤1 个；不要连续两页同一骨架；至少 1 页留白/静页。模板是语法不是菜单：封面可借，内页必须重新构图。详见 `references/art-direction.md` 与 `taste_audit.py`。
13. **对象级动画默认关闭（硬）**：Morph 是唯一的页间转场；默认不加 fade/wipe 入场。确需时一页最多 1 个、全稿最多 3 个（`taste_audit.py` 默认按单页 ≤1、全稿 ≤3 报错）；禁止三栏逐列淡入、四段逐段淡入、每个图组自动 Wipe 的“点击式 PPT”节奏。动画只做一次必要的揭示，不承担信息层级。**唯一例外**：`spatial-motion.md` 的 3 条要点“从 x 落下”——逐条 Wipe from top 是 3 个对象级动画（全稿额度已用满）；审计用 `taste_audit.py --max-slide-animations 3`，其余页仍 0，整份 deck 最多 1 次这种三连 Wipe。
14. **空间感：十字骨架 + 要点从 x 落下（已验证）**：极简页用一条横结构线 x、一条竖结构线 y，交点在左下；**节标题在 Q1、下缘与 x 相切；主标题在 Q3、竖排并平行 y**。要做出“要点从 x 下拉”的动效：状态 1 不放要点；状态 2 让轴线斜交（demo x −5°、y −12°），交点/标题移动，页间 **Morph 1.0s**；要点只存在于状态 2，**三条分别加 Wipe from top（After Previous，各 0.42s，01→02→03 依次）**，从 x 下方真正擦出。**不要用 group Wipe**（PowerPoint 365 会把组 Wipe 渲成软淡入，不像下拉）；逐条 Wipe 才是清晰的顶部擦除。页间仍是 Morph，不用 Cube/Flip；轴线用 **2D 旋转**（不是整页 3D 透视），文字保持清晰。整份 deck 最多 1 次带三连 Wipe 的 opener（3 个动画额度已用满），最多 3 条大要点；详见 `references/spatial-motion.md` 与 `assets/slide-space-demo.pptx`。连续锚点：`!!x` / `!!y` / `!!section` / `!!main` / `!!origin`；`bullet_1..3` 是状态 2 的入场对象，不算连续锚点。

### 配色模式与取舍

- **纸白 + 软黄（默认纸黄模式）**：白纸/墨/奶油保持；软信号黄 `#E9DD3E`（S80 · L58，已写入 token/模板/图标/3D）；可比较 `#EDE026`（S85，微降）与 `#E4DA44`（S75，更柔），原 `#FFEF00` 仅作高能备选。适合跳脱、编辑、封面/转场；不使用钢蓝大场。
- **纸白 + 亮钢**：钢蓝替代信号黄时提亮到 `#79AAC3`（比 `#6694AE` 更亮，约 S38 · L62）；纸白背景不变，技术但轻；不混用软黄作为信号。
- **钢蓝场 / 包豪斯**：钢蓝场 `#50798F` + 奶油/墨；严肃、几何、克制；适合系统/数据/机制；不铺黄场。**钢蓝场必须设计**（不是纯色平涂）：底层场色 + 幽灵字 + 奶油轨道/星 + 网格/半调 + 深蓝切片/叠层至少叠三层；预置 `steel-bg-icons/scope.jpg`、`steel-bg-bauhaus.jpg`，原生分层见引导式示例第 3 页。
- **软黄场**：软黄整版只作海报式高潮页（封面/转场/收尾短页）；不与钢蓝场并置。
- **取舍**：一页只选一个主色场；亮钢与软黄不要同时当信号色；钢蓝场 ↔ 全黄场不并置；同一 deck 里确定一个主导气质（纸黄=跳脱，钢蓝=严肃），其余作节奏变化。钢蓝背景作为选项已保存在 `assets/`。
- 模式例图与取舍/标题指南见 `assets/mode-examples.pptx` 与 `assets/mode-examples-preview.png`。软黄/亮钢均已作为可选模式保存；默认模板使用软黄 `#E9DD3E`。

## 模板与资产

| 路径 | 用途 |
| --- | --- |
| `assets/slide-template.pptx` | **A** 8 页模板：纸面封面、主张、三种底、墨色拆解、读数、海报卡、过程、收尾。蓝色已统一为钢蓝；全 8 页已设 Morph。 |
| `assets/slide-template-endfield.pptx` | **B** 8 页模板：纸白加载封面、四个动作、钢蓝图标星座、加载解剖、全黄切换（四圆帧）、3D 模型、钢蓝样本边界、全黄 READY 收尾；全 8 页已设 Morph。 |
| `assets/slide-preview.png` / `assets/endfield-template-preview.png` | 上述模板 8 页总览。 |
| `assets/slide-animation-demo.pptx` | A Morph 演示：三卡扇开 + 做法；3 页均已设 Morph。 |
| `assets/slide-3d-model-demo.pptx` | B 原生 GLB + 两视角 Morph + 边界页；3 页；全页 Morph 已写入，已验证识别。 |
| `assets/endfield-icons/` | 24 个原创图标：SVG + 白/黄/墨三套 PNG（48 网格，2.4 描边）。 |
| `assets/endfield-icons-preview.png` | 图标总览（白版；黄/墨版见目录）。 |
| `assets/loading-scene-a.png` / `loading-scene-b.png` | 原创加载屏 / 就绪屏（B 的加载解剖与切换帧来源）。 |
| `assets/scene-circle-a/b/c/d.png`、`transition-frames-preview.png` | 切换四圆帧：场景 A、遮罩、故障、场景 B。 |
| `assets/steel-bg-icons.jpg` / `steel-bg-scope.jpg` | 参考图启发的钢蓝平面图形底（原创：幽灵字、奶油弧、网格/半调、深蓝切片）。 |
| `assets/steel-bg-bauhaus.jpg` | 通用钢蓝背景选项（包豪斯/平直几何：网格、奶油弧、深蓝块面；无文字/无模型），用于严肃版面或钢蓝场封面。 |
| `assets/mode-examples.pptx` / `mode-examples-preview.png` | 6 页模式例图与指南：钢蓝场 / 亮钢替代 / 纸白软黄 / 软黄场 / 配色取舍 / 标题规则。 |
| `assets/guided-example.pptx` / `guided-example-preview.png` | **8 页引导式示例**：G1–G3 提问/简报、原生分层设计的钢蓝场（第 3 页）、图标、软黄换场、3D、边界、收尾；每页都有 `!!field` / `!!title` / `!!disc` / `!!orbit` 连续对象，全页 Morph。 |
| `assets/slide-space-demo.pptx` / `slide-space-demo-preview.png` / `slide-space-demo.gif` | **2 页空间感 opener**：x/y 十字骨架、Q1 节标题切 x、Q3 主标题平行 y；状态 2 轴线斜交 + 3 条逐条 Wipe from top（3×0.42s）把要点从 x 下拉；Morph 1.0s；PNG 四态、GIF 动画。 |
| `assets/endfield-model.png`、`field-terminal.glb` | 原创 3D 模型的透明静帧与原生 GLB（2.4 MB）。 |
| `assets/yhmx-tokens.css`、`starter-web.html`、`fonts/`、`textures/` | 网页伴页与 OFL 字体；蓝色 token 已改为钢蓝。 |
| `references/endfield-study.md` | B 研究方向：加载/切换/图标/颜色/字体/模板映射/边界；含参考图与钢蓝说明。 |
| `references/ppt-models.md` / `ppt-animation.md` | PPT 原生 3D、Morph、转场与近似做法。 |
| `references/design-language.md` / `geometry-color.md` | A 方向的编辑语言与跳脱几何/配色研究（蓝色输出统一为钢蓝）。 |
| `references/deck-playbook.md` | PPT 规格、A 版式、B 入口、python-pptx、交付检查。 |
| `references/guided-example.md` | 引导式设计的完整示例：G1 四个问题与回答、设计简报、方向、逐页故事板、Morph 接力与检查记录。 |
| `references/art-direction.md` | **味道检查**：视觉命题、色彩纪律、反模板构图、上屏预算、语体、锚点角色、动画克制与交付 taste gate；含 7 页反例拆解。 |
| `references/spatial-motion.md` | **空间感 opener**：x/y 十字骨架、象限排版、Morph 斜交 + Wipe from top；已验证参数、复现脚本、限制与调试手册（含参考 test.pptx 的取舍）。 |
| `references/guided-design.md` | 引导式设计：G0–G5 流程、首轮问题库、设计简报、逐页故事板与 Morph 接力、回访话术。 |
| `assets/tools/morph_transition.py` | 逐页写入 / 检查 PowerPoint 平滑（Morph）切换的脚本；支持 `--apply` 与 `--check`。 |
| `assets/tools/morph_continuity.py` | 检查 `!!` 锚点是否“演同一个角色”：全页存在、同类型、`!!disc` 面积/比例、`!!orbit` 不是线、`!!field` 满版；防止用名字凑检查。 |
| `assets/tools/taste_audit.py` | 检查软黄+亮钢共信号、对象级 fade/wipe 数量、单段文字过长与上屏密度；输出逐页统计。 |
| `assets/tools/build_space_demo.py` / `finish_space_demo.ps1` | 生成/完成 2 页空间感 opener：x/y 矩形轴、象限标题、Morph 1.0s、三条逐条 Wipe from top（0.42s each）。 |
| `references/web-playbook.md` | 网页伴页：token、骨架、组件、动效、无障碍。 |
| `references/three-d.md` | YHMX 3D/着色器研究；白模与材质方法。 |
| `references/source-index.md` | YHMX 与 Endfield 本地研究路径/索引。 |
| `assets/README.md` | 完整资产清单、字体、重建步骤、使用方式。 |
| `NOTICE.md` | 来源、许可、研究边界与参考图声明。 |

## 工作流程

1. **引导式需求探索（G0–G2）**：按 `references/guided-design.md` 提问 → 回执设计简报 → 推荐 A / B / 混合方向与主气质；同时记录 **语体/register**，并写一条内容专属的**视觉命题**（内容 → 图形机制），按 `art-direction.md` 做取舍。没问清楚前不要生成正式页；用户授权免问才可跳过。
2. **故事板 + 平滑连续性规划（G3）**：用 8 页骨架（A 见 `deck-playbook.md`，B 见 `endfield-study.md`）或用户页数起草逐页表，逐行写明**上屏文字（≤字数预算）／页面任务／主视觉机制／Morph 接力（锚点角色 → 变化）**。给用户确认后再动手；确认后的表就是制作与检查的契约。
3. **搭骨架与套系统**：先定场色（纸/墨/黄/钢蓝）、网格与字体层级；再套图标、刻度/圆/轨道/三角与页眉页脚。A/B 共用一套系统；B 的钢蓝场必须设计（预置设计底或原生分层），不是纯色；不把参考图的官方角色/Logo 放进任何交付物。需要动效或 3D 时先读 `ppt-animation.md` / `ppt-models.md`。可对照 `references/guided-example.md` 与 `assets/guided-example.pptx` 的完整做法。
4. **按 Morph 兼容方式制作**：先做静态页；所有跨页连续对象都用原生形状/文本/图表并稳定命名（必要时 `!!` 前缀），分组移动，位图只做稳定锚点或淡入；每页都写入平滑切换。python-pptx 无动画 API，使用 `assets/tools/morph_transition.py` 的已验扩展 XML，或在 PowerPoint 中逐页设置。**锚点演同一个角色**：`!!disc` 始终是主要圆盘，不能缩成小章；`!!orbit` 是椭圆不是分隔线；`!!title` 是真正主标题；锚点不能缺失。对象级 fade/wipe 默认不加（见规则 13）。
   需要“十字骨架 + 要点从 x 落下”的 section opener 时，按 `references/spatial-motion.md`：x/y 用细矩形轴，标题放 Q1/Q3 且满足相切/平行；状态 2 轴线斜交（x −5°/y −12°），页间 Morph 1.0s，三条要点分别做 Wipe from top（After Previous，0.42s each）；不要用 group Wipe（会变淡入），不要去做整页 3D 倾斜。
5. **检查与渲染**：加载 `office` skill；逐页渲染 1600×900；检查溢出、重叠、断行、对比度、字体替换。运行三条检查：`morph_transition.py --check`（每页 Morph）、`morph_continuity.py --check --anchors "!!field,!!title,!!disc,!!orbit"`（锚点语义）、`taste_audit.py --check`（双信号/动画/长段落）；再人工过 `art-direction.md` 第 8 节 taste gate。在目标 PowerPoint 逐页放映检查配对过渡，并准备静态 PDF 回退。
6. **交付与回访（G5）**：说明视觉命题与语体、选了 A/B、所用模板/资产、钢蓝与信号黄的角色、Morph 连续链与目标版本、回退与原创声明；最后问一次具体修改意见。不要声称未验证的兼容性。

## 默认决策（用户没指定时）

- **格式**：PPT 16:9（13.333×7.5 in），8 页左右；网页只在明确需要时做。
- **起点**：研究/编辑/工业/纸面 → A；游戏/科技/发布/加载/图标/3D → B；不确定时默认 A 结构 + B 的加载/模型页，但保持同一套配色与几何。
- **美术方向 / 语体**：默认按研究/课堂的克制编辑语体；先定视觉命题与一个主模式，再选模板。课堂/答辩默认判断句、无网络热词、无 `？！`；除非 brief 明确要求，不把“海报腔”带进学术场合。
- **配色**：纸白为默认；信号黄只做小动作/读数；6 页以上至少一个设计过的钢蓝场或结构面板（除非用户明确纯纸面）；亮钢 `#79AAC3` 不与软黄同页当信号；不用亮钴蓝/霓虹多色。
- **字体**：PPT 用 Arial Black / Consolas / 微软雅黑；网页用 `assets/fonts/` 的 Anybody / FieldSC / Martian Mono（或系统回退）；不打包游戏字体。
- **动效**：**每页强制平滑（Morph，默认 0.7s，按对象）**；先满足静态可读，再让同名原生对象接力。**对象级 fade/wipe 默认 0 个**；确需时一页 ≤1、全稿 ≤3，不能逐列/逐段淡入或做点击式 PPT。原生 3D 单物体用同名两视角 + 每页 Morph；复杂运动可预渲染视频，但页间仍是 Morph。不依赖自由拖拽。
- **空间感**：非默认，不必每页用；当合适时用 1 个 section opener：十字骨架、Q1 节标题切 x、Q3 主标题平行 y；状态 2 轴线斜交（x ≈ −5° / y ≈ −12°），Morph 1.0s；三条要点分别 Wipe from top（0.42s each，共 3 个对象动画），详见 `spatial-motion.md`。不要用 Cube/Flip/Rotate 页间转场替代 Morph；最多 3 条大要点；全稿只用 1 次三连 Wipe。
- **图片/3D**：没有用户素材时用本 skill 的原创资产或明确标注的原创示意；不伪造截图/数据；不复制参考图中的角色、Logo 或官方图形。
- **B 的钢蓝背景**：作为选项保存（`steel-bg-*.jpg`，本身已是设计场）；用于图标/样本等系统页或严肃封面，不要每页都铺；**大面积钢蓝必须设计，不是纯色平涂**——预置设计底或原生分层（幽灵字 + 奶油弧 + 网格/半调 + 深蓝切片/叠层），详见 `assets/guided-example.pptx` 第 3 页。确保标题、正文和数字清晰。与纸黄版本二选一为主，不要在大黄场旁并置大钢蓝场。

## 硬性禁止

- 不把《明日方舟：终末地》或 YHMX 的 Logo、角色、UI 截图、加载场景、图标、字体、3D 模型、海报成图当自己的素材；不随包分发任何解包产物；不暗示官方授权/合作。用户提供的参考图仅作 study reference，不打包、不裁剪、不冒充。
- 不用亮钴蓝 `#174FC4` 或旧 B 霓虹色（`#FFF100` / `#FF4C4F` / `#00C2ED` / `#0ACB60` / `#FF6A00`）作为输出配色。
- 不做旋转卡片堆叠、切角票券、满页多色拼贴或随机几何；B 的主几何是圆盘/刻度/轨道/三角/圆形帧，不是卡片网格。
- 不把解包学习的东西改写成“可商用素材包”；方法可学，素材需原创或获授权。
- 不得用非平滑的页间转场（淡出、擦除、推入、随机转场等）替代 Morph；不得只给个别页设平滑而其余页硬切。不用长循环动画、弹跳/逐字入场替代内容层级；不让 3D/动画成为唯一信息载体；不伪造加载进度。
- 不将所有页压成同一种矩形卡片网格；不用 emoji、感叹号、空泛热词、假数据。
- 不将未验证的 PowerPoint 版本/网页兼容性说成保证；3D/动画交付前要实测并提供回退。
- 不用纯色平涂大面积钢蓝场（`#50798F` 铺满一块/一个矩形）冒充“钢蓝设计”；大面积钢蓝必须是带幽灵字/网格/弧线/切片等层次的设计场，且不得用参考图或游戏原图当背景。
- 不在同一页把亮钢 `#79AAC3` 和软黄 `#E9DD3E` 同时当信号；不用黄色荧光笔式文字高亮；不用等宽三栏 + 顶部黄条 + 满宽黑带当作每页默认骨架。
- 不用假的 `!!` 锚点凑连续性（小章 `!!disc`、横线 `!!orbit`、末页缺失、比 `!!title` 更大的无名 hero）；不要给三栏逐列 fade、给每段自动 Wipe。
- 课堂 / 答辩 / 正式汇报在用户没有要求整活时，不用 `？！` 连用、网络热词、空泛巨型问号或 clickbait 句式；用户明确要整活/玩梗时尊重用户选择。
- 不用 Cube / Flip / Rotate 等页间转场替代 Morph；空间感按 `spatial-motion.md` 的十字骨架 + Morph 斜交 + 三条逐条 Wipe from top，不要用 group Wipe，也不要做整页 3D 倾斜（除非用户明确要求）。不要为了“空间感”把整段正文/小字脚注塞进 Q4；要点最多 3 条。
