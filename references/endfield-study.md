# 《明日方舟：终末地》界面研究：加载、切换、图标与 PPT 转译

> **研究样本**：本机安装的 Arknights: Endfield PC 客户端（`Endfield_Data/StreamingAssets`，VFS `codeVersion 5`，version `28793826`）。
> **只用于学习**：通过 EndfieldStudio 的 VFS 解密 + UnityFS 解析管线在本地解包，观察界面、图标、加载与过渡。**本 skill 不包含任何游戏原图、Logo、角色、字体、模型或 UI 截图**。模板中的场景、图标、3D 模型与文字全部是原创重制；Endfield 名称只用于说明研究来源，不代表官方或获得授权。
> **方法**：抽取 17,819 个 UI 图像 bundle、23,260 张图像（约 8.38 GB）；导出 1,567 个 Lua 文件、799 个 Table JSON；解析 BundleManifest；查看 UI prefab 的子资产及 Lua 逻辑。动画曲线（AnimationClip 的 ACL 压缩缓冲区）未完整解码，因此“节奏”来自 Lua 流程与结构观察，不是逐帧还原。
> **研究产物位置**（本机、不随 skill 分发）：`D:\DSH workspace\_endfield\`（`ui_extract/`、`lua_dump/`、`table_dump/`、`study_sheets/`）；工具源码：`D:\DSH workspace\_endfield\EndfieldStudio\`。

---

## 1. 视觉判断：一套“正在运行的系统”

游戏里的界面不是“内容排版”，而是一台**正在运行、正在切换、正在加载**的设备：

- **画面优先**：加载与过场先给全屏场景/渲染图（约 2640×1920），UI 只占边缘；
- **信息克制**：小 Logo、NOW LOADING、TIPS、进度条；不做复杂导航；
- **深色工作区**：内容界面的底多为近黑/深蓝黑；白色线性图标承担主要动作；
- **一个高饱和信号**：黄色是当前项/主操作，其他颜色（红、青、绿、橙、洋红）用于状态、稀有度与类型；
- **空间变化**：切换不是“换页”，而是通过遮罩、抓屏、故障块、地图过渡表达“现在进入另一个空间”；
- **两套图标**：界面动作图标是白色符号；道具/武器/角色头像则是全彩、高细节的插画体系，不混用。

对 PPT 的启示不是“复刻终末地界面”，而是学习它的**页面状态感**：一页是一个系统状态；用全屏场景建立地点，用极简 HUD 告诉观众当前状态，用过渡来讲“现在去哪”。

---

## 2. 加载（Loading）：全屏场景 + 极简 HUD

### 2.1 原工程证据

| 证据 | 观察 |
| --- | --- |
| `UI/Panels/Loading/LoadingCtrl.lua` | 打开 Loading 面板，读取 tip 配置的标题/正文；`bgImg.LoadSprite("Loading", bgName)` 与 `maskImg.LoadSprite("Loading", bgName.."_bg")`；进度条每帧写入 `GameWorld.levelLoader.progress`；退出前调用 `PlayAnimationOutWithCallback`，期间可被额外加载系统阻塞（`m_extraLoadingSystems`） |
| `UIConst.lua:213`、`613-620` | `UI_LOADING_BG = "Loading"`；`SweetPie` 使用专用 prefab `SweetPieLoadingMask.prefab` 与自定义遮罩 |
| `LoadingConst.json` / `LoadingTypeTagTable.json` | 默认背景 `bg_loading_default_1`；按 typeTag 分组：工厂、地图、战斗、升级、地底、活动等各有背景组 |
| `LevelLoadingTable.json` | 关卡到 `bgNameGroup`、`typeTags`、`regularTipsKeyGroup` 的映射：加载图与提示是“按目的地配置”的 |
| `LoadingTipsTable.json` | 每条 tip 含 `text`、`tipsTitle`、`typeTag`、解锁条件；加载时不堆信息 |
| `LoadingCtrl.lua:15` | 小 Logo 用 `Loading/deco_loading_txtlo`；尺寸 228×136 |
| 抽出资产 | 69 张加载场景（大多 2640×1920）；`deco_loading_txtimage` 为 116×20（“NOW LOADING”）；`deco_loading_txttips` 52×24（“TIPS:”）；圆形/环形加载图标 24–208px；`loadingbar_bg` 60×28；`_bg` 文件为 260×76 的暗色渐变条 |
| `SweetPieLoadingMask.lua:58-87` | `LOADING_SEQUENCES` 提供帧图列表（`picNames`）与 `frameDuration`；随机 sequence；可 `resumeLastPlayback`；`maxCachedFrameCount = 2`；可选 `useScreenshot` 做场景模糊；`staticBlur` 使用固定背景 |

> 说明：`_bg` 文件与加载面板 prefab 的具体摆位没有完全解析；我们基于 Lua、图片尺寸与常见 HUD 组成重建“设计模式”，不是逐像素复刻游戏加载屏。

### 2.2 视觉配方

1. **背景**：全屏、无边框、强氛围的 key art；同一目的地尽量用同一场景。画面本身是“到达感”的来源。
2. **遮罩/暗部**：底部或角落压暗，放“NOW LOADING / TIPS / 进度”；不要让 HUD 变成另一张海报。
3. **极小元素**：Logo/小图标 <150px；提示文本一条；进度条细；重要动作只有一个（等待）。
4. **加载图标**：环形/半环/三角序列等变体；小尺寸多用 24–56px；动画循环但不抢主画面。
5. **进场/退场**：面板/遮罩用 in/out 动画退出；关闭时避免重复淡入（`CommonMaskCtrl.lua:147-150` 在 Loading 关闭过程中把 fadeInTime 设为 0）；先完成状态再关闭。
6. **按场景换图**：不要用同一张通用背景配所有内容；让加载画面“预告目的地”。

### 2.3 跳到 PPT

- 把封面当成“加载屏”：保留全屏氛围，但统一后采用纸白 + 墨盘/黄日/自建 3D 模型 + 左侧大标题 + 底部 HUD（NOW LOADING、进度、TIPS）。见 `slide-template-endfield.pptx` 第 1 页；加载屏独立静帧见 `assets/loading-scene-a.png`。
- 把“加载配方”做成独立讲解页：右侧一张完整加载屏，左侧 5 条编号拆解（标识、主视觉、进度、TIPS、进退）。见模板第 4 页。
- 不要伪造“无限加载”：进度条要么给真实进度，要么明确写成示意；如果是模板，用静态 68%/73% 这样的“状态截图”并说明可改。
- 若要动：**每一页仍都要设平滑 Morph**；让 hero 图与主文字稳住，用同名原生小形状把状态控件/进度/标签接力移入；或把 3–5 帧加载状态做成同页对象动画/每页仍为 Morph 的序列。不要用长循环的陀螺旋替代真实进度。

---

## 3. 切换（Transition）：给“空间变了”一个动作

### 3.1 原工程里的几类切换

| 类型 | 原工程线索 | 观感 |
| --- | --- | --- |
| 面板/场景 UI 过渡 | `UIManager.lua` / `UICtrl.lua`：每个面板带 `animationWrapper`，通过 Animator in/out clip + `PlayAnimationIn/Out`；`PlayAnimationOutWithCallback` 确保退场完成再关闭；部分交互用 DOTween | 快、轻、可中断；面板像机械件滑入/停靠 |
| 抓屏故障 / 块状马赛克 | `BlockGlitchTransitionCtrl.lua`：`ScreenCaptureUtils.GetScreenCapture` 抓当前画面 → RawImage → 材质动画（`M_ui_block_noise`）+ `Au_UI_Event_SquareMosaic_Glitch` 音效；期间阻断输入 | “电视/信号丢失”式空间切断；强风格、短促 |
| 地图/区域遮罩 | `MapTransitionMask` 面板；动画资源 `map_transitionmask_in/out`、`map_mask_switch_in/out`；地图区域还有 `regionmap3d_switch_in` 等 | 用遮罩/开合说明“进入地图/区域” |
| 通用遮罩 | `CommonMaskCtrl.lua`：黑/白/AlphaBlock/SweetPie 等 mask type；自定义 SweetPie mask 使用 `miBingMask` 与 in/out 动画；加载关闭时避免淡入叠加 | 大面积色块 + 简单几何/序列帧，稳定可复用 |
| 序列帧遮罩 | `SweetPieLoadingMask`：帧图序列 + 帧时长；可随机并可恢复播放 | 卡通/主题活动式的短循环 |
| 贴图擦除 | 抽出的 `common_wipes.png` / `common_wipes1.png`（约 104×72 / 104×100）等 | 用渐变/擦除纹理做软切；适合作为辅助 |

> 动画曲线与精确时长未能从 ACL 压缩数据里完整读取；上表描述的是**结构、素材与流程**。设计上的共性是：**0.3–0.8s 的状态变化，先给结果再给细节，退场完成再关闭面板**。

### 3.2 在 PPT 里怎么近似

| 做法 | 做法细节 | 局限 |
| --- | --- | --- |
| **平滑 Morph（每页强制）** | 复制页、保持对象同名；只改变原生形状的位置/旋转/尺寸/颜色；**每一页（含首尾）都设 Morph（byObject，约 0.7s）**。适合加载→HUD、卡片扇开、模型换视角。 | 只能补间同一批对象；文字变化多时别让整页文字当主角；旧版/非 PowerPoint 可能回退淡出。 |
| **遮罩/色块接力（对象级，不是页间 Wipe）** | 页间仍用 Morph。可在同一页用全屏色块做对象级擦除/入场；或让同名超大圆/斜切形状在相邻页开合，把遮罩状态设计成连续对象。 | 没有真正的动态人物遮挡；复杂形状需要多页或视频；不得把 Wipe 设为页间转场。 |
| **故障/块状** | 先导出当前页截图；在 PPT 里叠黑/白方块、错位条、红青偏移，或用多帧图片。真正随机的块状故障建议做成 MP4。 | 手工方块不能随机；静态只能做关键帧。 |
| **序列帧** | 4–8 张小图按序“出现/消失”；或者用 GIF/视频；展示时保持一个静态定格。 | 文件与帧数受限；要控制文件大小。 |
| **记录当前页** | 在 PPT 中先切到目标页/复制当前页，用“截图”或导出 PNG 作为下一张的“被抓取画面”；再叠方块/遮罩。 | 需要在制作时完成，不是现场实时抓屏。 |

**不要**用 PowerPoint 自带的花哨转场（立方体、旋转、蜂巢、碎裂等）模拟游戏转场；它们也与本 skill 的硬规则冲突。**每一页的页间切换只用平滑（Morph）**，加载/切换的强风格来自你设计的同名对象连续接力、色场生长与克制的对象级辅助；需要遮盖/故障时优先用同名原生遮罩状态或视频。

---

## 4. 图标（Icons）：白色符号 + 一个黄色当前态

### 4.1 抽到的规模

- `icon` 类：4,237 张（白色/单色 UI 符号为主，也有少量徽章/技能图标）；
- `icon_round`：44 张（角色圆形头像）；
- `item`：4,099 张（全彩道具/材料）；
- `weapon`：351 张（全彩武器）；
- `decoration`：4,253 张（界面装饰/边框/分割线）；
- `button` 292 张、`common_ui` 112 张；另有 `ui`、`title`、`progress` 等。
- 常见尺寸：UI 符号 40×40、44×52 等；圆形/环形 16–208px；头像 156×156；按钮/底图则更大。

### 4.2 观察到的语法

1. **白色为主**：系统/导航/动作图标大多是白色（或极浅灰）单色，放在深色界面上；线条干净，形状简单。
2. **黄色是当前**：选中项、主操作、高亮状态使用高饱和黄色（实测常见 `#FFF100`）；其他颜色只做特定状态/类别。
3. **两套体系不要混**：
   - *UI glyph*：单色线性/面性符号，强调可读、统一、缩小不糊；
   - *Item/weapon/portrait*：全彩、材质感强、构图独立，是“物件肖像”，不是线性 UI 的放大版。
4. **几何基础形**：圆、六边形、三角、菱形、切角；UI 按钮与底图常见圆环、胶囊、细边框、斜线/网格填充、角标、箭头/三角标记。
5. **状态不只靠颜色**：当前项通常同时有黄色 + 形状/位置/描边变化；但颜色是最快的那一层。
6. **装饰有功能**：环形刻度、圆环底、扫描线/网格、标签、状态点；装饰是系统状态的一部分，不是随机贴图。

### 4.3 本 skill 的图标规范（原创）

`assets/endfield-icons/` 是**本 skill 原创的 24 个图标**，不复用游戏图标；SVG 可改，每枚提供白色、黄色与墨色三套 PNG（192px；墨色用于纸面/浅底）。

- 网格：48；线宽：2.4；圆头/圆角连接；
- 显示尺寸：44 / 32 / 24px 三档；24px 仍须可读；
- 默认白色；当前项/主操作黄色；
- 一套里只混用 2–3 种基础形（圆/六边形/三角/切角）；
- 图标负责动作，文字负责含义；不要用图标单独承担关键信息；
- 一套 PPT 里选 6–12 枚就够，不要把所有图标都摆出来。

> 注意：上述 48 网格/2.4 描边/24–44 三档是**本 skill 为 PPT 统一而定的规范**，不是对游戏源文件的逐像素还原。游戏图标的原始尺寸与绘制方式不完全一致；我们只继承“白色 + 黄色当前态 + 简洁几何”的方法。

### 4.4 PPT 做法

- 用 `assets/endfield-icons` 的 PNG；SVG 源在 `assets/endfield-icons/svg/`，可改形/改色后重导；`assets/tools/build_endfield_icons.mjs` 是本次用的导出脚本（需要 Node + `playwright-core` + Chrome）。
- 图标页可以用圆盘/星座排布（当前模板：外圈 15 + 内圈 8 + 中心 1，共 24 枚），也可以用等距网格；不要用圆角大卡片堆叠。只点亮一个当前项。
- 图标配 2–4 个字的标签 + 一句说明；不要做成只有图标的“猜谜页”。
- 全彩 item 图仅作为案例/对象展示，不要与白图标混成一个“图标表”。

---

## 5. 颜色、字体与版式

### 5.1 从素材中测到的颜色

**加载场景（12 张抽样合成，中位切分）**：深钢蓝黑 `#151D22` / `#040505`；灰蓝 `#67676F`；尘蓝 `#A6B7C7`；浅雾白 `#E7ECF1`；钢青 `#3F6178`；暗蓝 `#193342`；米灰 `#D3D1CF`；暗棕紫 `#473F47`；午夜黑 `#0B1415`。整体是**暗色电影感 + 低饱和自然色**，不是荧光渐变大礼包。

**图标/界面高饱和色（从数万像素实测）**：黄色 `#FFF100`（最高频）；珊瑚红 `#FF4145` / `#FF4C4F`；深红 `#DD2C4C`；橙 `#FF510D` / `#FF6A00`；金 `#FFD800` / `#FFDE00`；青 `#00C2ED` / `#19D1FF`；绿 `#0ACB60`；黄绿 `#BDEA00` / `#C7FF00`；洋红 `#F21779`；蓝 `#468BC5`；紫 `#8947FF`；中性白 `#FFFFFF`、黑 `#000000`。

> 这些是从解包素材里采样的颜色，不是官方 design token；不同主题/活动会变化。用于新作品时把它们当作**角色与对比关系的参考**，按你的品牌重新取值。

### 5.2 统一输出 token（A / B 共用）

> 上面 5.1 是**研究观察**：游戏实测的深底霓虹色（`#FFF100` / `#FF4C4F` / `#00C2ED` / `#0ACB60` / `#FF6A00` 等）只说明原界面的角色关系，**不是本 skill 的输出色板**。本 skill 统一采用下面这套纸白 + 信号黄 + 钢蓝，A/B 相同。

| 角色 | 值 | 用法 |
| --- | --- | --- |
| 纸白 | `#F5F5F3` | A 默认底；B 的纸面页/封面；网格与留白 |
| 墨 | `#171819` | 主文字、线、墨盘；A 的墨色拆解页；B 的底部总结带 |
| 信号黄（软） | `#E9DD3E`（整版黄场同值；原 `#FFEF00` 仅作高能备选） | 当前项、关键动作、进度、重点数字；A 的黄块/黄日 |
| 奶油 | `#F3F2E9` | 纸面辅助、圆盘、标注底；B 的奶油圆/圆环 |
| **钢蓝（主）** | `#50798F` | 旧钴蓝的替代：B 图标/样本页的钢蓝图形场，轨道/指针/进度/弧线，A 的钢蓝面板 |
| **钢蓝（浅）** | `#6694AE` | 钢蓝背景上的浅层、幽灵字、大弧、次级块面；不要和主钢蓝大量对撞 |
| 深钢蓝 | `#2E4C5E` | 钢蓝背景的低对比图案/切片/阴影；不要当正文色 |
| 中性灰 | `#777A7D` / `#BCC1BA` | 标签、说明；正文保持足够对比 |

**用法**

- 纸/墨/黄是主角；钢蓝是统一 accent。B 的图标页、样本页各用**一个**钢蓝图形场；其它页只用小面积钢蓝（轨道、指针、进度、弧线）。一张 deck 不要再出现亮钴蓝或旧 B 的荧光多色。
- **钢蓝不是纯色块（硬）**：大面积钢蓝场必须是一张**设计过的平面构图**，参考用户提供的 Endfield 主视觉的**平面语言**：钢蓝场 + 奶油轨道弧/星 + 幽灵大字 + 细网格/半调 + 深蓝斜切面板/叠层；不能只铺一个 `#50798F` 矩形或圆。至少叠三层；小面积信号/指针/进度可用相对实色，但不能整页只有一块纯钢蓝。预置设计场 `steel-bg-icons/scope/bauhaus.jpg`；原生分层做法见 `assets/guided-example.pptx` 第 3 页与 `build_guided_example.py`。背景保持低对比，正文/数字必须清楚。该参考图仅作研究，不打包、不复制角色/Logo/成图。
- 黑/白是画面骨架；信号黄比钢蓝面积小但优先级更高（当前态）。若一个页面同时需要大钢蓝和大黄场，拆成两页。
- 实测色（5.1）和本输出色板都只用于方法与角色关系，不代表官方 token。

### 5.3 字体

游戏初始 UI 字体资产里能看到 `jovannylemonad_bender_bold.otf`、`novecentowidebold.otf` 等文件名；**本 skill 不包含这些字体**（版权/许可需另行确认）。统一后，A/B 的 PPT 模板都用同一套系统字体：

- 英文展示/数字：**Arial Black**；大标题紧排，数字可极大；
- 等宽标签/编号：**Consolas**；
- 中文：**微软雅黑 / Microsoft YaHei**（重标题用 Bold）；
- 网页伴页：Anybody（展示）/ FieldSC（中文）/ Martian Mono（标签），见 `assets/fonts/`；
- 原则：英文全大写 + 宽字距做技术标签；大标题粗重紧排；正文干净；一套页里不超过 2–3 个字族角色。B 不再默认 Bahnschrift，避免与 A 的字体语言分离。

### 5.4 版式

- 16:9；12 栏；左右 0.62in 边距；页眉/页脚用 A 式小号等宽标签 + 细线锚点，A/B 共用。
- **A**：纸白为主，巨型标题、纸面卡片/墨色拆解、读数、过程；2–3 页换底（墨/钢蓝/全黄）。
- **B**：纸白封面（墨盘/黄日/模型/加载 HUD）→ 纸白四动作（圆形图标 + 墨色总结带）→ 钢蓝图标星座 → 纸白加载解剖（一张完整加载屏 + 5 条编号）→ 全黄切换（四圆帧 + 方法）→ 纸白 3D → 钢蓝样本边界（奶油圆章）→ 全黄 READY（100% 表盘）。
- 加载页：场景 + 极简 HUD + 一条提示 + 一个进度；不要堆按钮与列表。封面和加载屏可以保留全屏氛围，但用统一的纸白/墨/黄/钢蓝语言。
- **一个页面只保留一个几何主角**：墨盘/黄日、刻度环、图标星座、四圆帧、奶油圆章、100% 表盘等选一个；其余元素服务信息与对齐。
- 不使用旧 B 的深色霓虹 HUD、旋转卡片堆叠、切角票券、满页多色拼贴。B 的“跳”来自尺度、留白、单一强形状与干净的色彩角色。
- **标题规则**：主标题独立成立，不写解释型副标题，**标题末尾不加句号**；需要时只留一句概括（≤20 字/半句），不把主标题拆成步骤。B 模板已改写为 `加载，先给气氛` / `换场` / `把模型放进幻灯片` 等短标题，封面只留一句概括副标题。

### 5.5 钢蓝背景与纸黄模式（取舍）

- **钢蓝场 / 包豪斯（严肃）**：钢蓝 `#50798F` 场 + 奶油/墨；适合系统、数据、机制、架构；不铺黄场。**钢蓝场必须有设计**：场色 + 幽灵字 + 奶油弧 + 网格/半调 + 深蓝切片/叠层至少叠三层，不是纯色平铺。背景选项：参考风 `steel-bg-icons/scope.jpg`，通用包豪斯底 `steel-bg-bauhaus.jpg`；原生分层做法见 `assets/guided-example.pptx` 第 3 页。与白纸版同时使用时，一页只选一个主色场，钢蓝场不与全黄场并置。
- **纸白 + 亮钢（替代信号黄）**：纸白/墨不变，钢蓝替代信号黄时提亮到 `#79AAC3`；技术但轻。不要同时把软黄当信号色。
- **纸白 + 软黄（跳脱）**：纸白/墨/奶油保持；信号黄从 `#FFEF00` 降到 `#E9DD3E`（S80/L58，已作为默认纸黄）；另见 `#EDE026` / `#E4DA44` 两个档位；适合编辑、封面、转场；不使用钢蓝大场。
- **软黄场**：只作封面/转场/收尾短页；不与钢蓝场并置。
- 取舍：一套 deck 定一个主导气质——纸黄=跳脱，钢蓝=严肃；亮钢和软黄不要在同一页同时当信号。上述数值已写入 token/模板/图标/3D；模式例图见 `assets/mode-examples.pptx`，包含引导页/设计场/四锚点 Morph 的完整 8 页示例见 `assets/guided-example.pptx` 与 `references/guided-example.md`。

---

## 6. PPT 模板 `slide-template-endfield.pptx`（Field Terminal，统一后）

| 页 | 内容 | 对应研究 |
| --- | --- | --- |
| 01 | 纸白加载封面：巨型 FIELD / TERMINAL + 信号黄中文块 + 加载 HUD；右侧墨盘/黄日/原创 3D 模型 | 加载屏的“场景 + 极简 HUD” |
| 02 | 四个动作：加载 / 图标 / 切换 / 模型；四列编辑式条目 + 墨色总结带（无卡片） | 设计语言总览 |
| 03 | 钢蓝图标星座：外圈 15 + 内圈 8 + 中心选中态；钢蓝参考底 + 幽灵字/轨道/网格 | 白符号 + 黄当前态；图标规范 |
| 04 | 加载解剖：右侧完整原创加载屏，左侧 5 条编号拆解 | 加载逻辑与 HUD 配方 |
| 05 | 全黄切换页：四圆帧（Scene A / Mask / Glitch / HUD B）+ 三种实现 | 四类过渡 + PPT 近似 |
| 06 | 原生 3D 模型：纸白页 + 墨盘黄日舞台；方法、格式与回退 | 回答“PPT 里怎么放模型” |
| 07 | 钢蓝样本边界：23,260 / 4,237 / 69 / 0；奶油圆章写明“解包只用于学习” | 解包学习的规模与合规边界 |
| 08 | 全黄 READY：100% 钢蓝表盘 + CTA + loading complete | 加载完成的状态收束 |

模板是**原创重制**：加载/就绪屏由本 skill 用原创几何、原创 3D 模型与系统字体生成；图标来自 `assets/endfield-icons`（白/黄/墨三态）；钢蓝背景由 `assets/tools/make_steel_bg.py` 原创生成；文字/版式/分镜为本 skill 编写。它**不是**游戏 UI 的截屏复刻，也不包含游戏 Logo/角色/原图，也不包含用户提供的参考图。

配套动效/模型：

- `assets/slide-animation-demo.pptx`：A 方向三卡扇开 Morph；全 3 页均设平滑。
- `assets/slide-3d-model-demo.pptx`：B 方向原生 GLB + 两视角 Morph + 能力边界；全 3 页均设平滑，见 `references/ppt-models.md`。
- 其他：`assets/slide-template.pptx`（Field Notes 纸面起点）、`assets/starter-web.html`（网页伴页）。

---

## 7. 做 / 不做

| 做 | 不做 |
| --- | --- |
| 把加载画面当作“场景状态”，只放一条提示、一个进度、一个小标记 | 把加载页做成满屏按钮/三栏列表/五个 CTA |
| 白色 UI 图标 + 一个黄色当前态 | 每个图标一种颜色、整页都在发光 |
| 用遮罩/抓屏/fault 表现“空间变了” | 用随机 PPT 转场假装高级 |
| 让全彩对象图单独成组 | 把道具/武器插画缩成 24px 当 UI 图标 |
| 原生 3D 只负责一个物体与几个视角 | 指望 PPT 实时旋转、拆解、粒子、CAD 交互 |
| 统一用纸白/墨/信号黄/钢蓝；需要氛围时用钢蓝平图或全黄页 | 用旧 B 的深底霓虹配色；一个页面混亮钴蓝与钢蓝；把用户参考图/角色/Logo 当作素材 |
| 模板内所有图/图标/模型原创，注明学习来源 | 把解包出的游戏图、Logo、角色、字体、模型放进交付物 |
| 保留 PNG 静帧和 2D 回退 | 让 3D/动画成为唯一信息载体 |

---

## 8. 重新解包与继续研究

- 工具：EndfieldStudio（`https://github.com/EIHRTeam/EndfieldStudio`，构建自 AnimeStudio，VFS 解密来自 fluffy-dumper；本地构建时用 .NET 9 SDK）。本地研究副本在 `D:\DSH workspace\_endfield\EndfieldStudio\`，不是本 skill 的一部分。
- 研究流程（本地）：
  1. 用 `list` 查看 Block / VFS 版本；用 `extract` 按 bundle 列表抽取 UI 图像（本项目导出 17,819 个 bundle、23,260 张图）；  
  2. 用 `dump --block Lua`、`--block Table`、`--block BundleManifest` 导出脚本/配置/清单；  
  3. 用 BundleManifest 把 UI 路径映射到 bundle，按需查看加载、地图切换、图标与动画；  
  4. 用 `original` 抽取 bundle 子资产（如 `deco_loading_txtimage`、`uimeshvfxeffect` 相关包）；注意 `original` 默认只解码部分类型，prefab 多记录为 indexed，不是完整工程。
- 已知限制：AnimationClip 的关键帧由于 ACL 压缩未完整解析；Prefab 层级未完整还原；字体/贴图许可需单独确认。我们研究的是**设计方法**，不是复刻工程。
- 关键文件：`Data/LuaScripts/UI/Panels/Loading/LoadingCtrl.lua`、`UI/Panels/BlockGlitchTransition/BlockGlitchTransitionCtrl.lua`、`UI/Widgets/SweetPieLoadingMask.lua`、`UI/Panels/CommonMask/CommonMaskCtrl.lua`、`Common/Core/UIManager.lua`、`Common/Core/UICtrl.lua`、`Const/UIConst.lua`；Table：`LoadingConst`、`LoadingTipsTable`、`LoadingTypeTagTable`、`LevelLoadingTable`；UI 字体：`assets/beyond/initialassets/ui/fonts/*`。
- 记住：这些都是**学习材料**。真要商用/公开发布，重新绘制图标、重做场景、重制模型、重新排版，并遵守各素材许可。

---

## 9. 参考链接

- EndfieldStudio：https://github.com/EIHRTeam/EndfieldStudio
- AnimeStudio：https://github.com/Escartem/AnimeStudio
- 工具说明（VFS / AnimationClip 等限制）：见 EndfieldStudio README。
- 本 skill 的 3D 模型说明：`references/ppt-models.md`。
- 用户提供的 Endfield 主视觉参考图：仅用于选择钢蓝 `#50798F` / `#6694AE` 与研究平面语言；不打包、不复制角色/Logo/成图。钢蓝背景为原创生成（`assets/tools/make_steel_bg.py`）。
- 本 skill 的动效说明：`references/ppt-animation.md`。
