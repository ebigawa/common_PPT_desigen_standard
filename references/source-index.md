# 源项目索引（继续深挖时看这里）

项目目录：`D:\终末地模型、美术`（`Yhmx6/YHMX` v3.0.1，HEAD `bf35653`）。
以下文件路径均相对于该目录。引用时请遵守 MIT（代码）与 CC BY-NC 4.0（原创视觉/正文）的边界；品牌名称与标识仅标识原作者。

## 设计系统 / 规范

| 文件 | 能学到什么 |
| --- | --- |
| `art-library/DESIGN.md` | 官方设计系统总结：主题、色板角色、字体层级、组件、图层、动效、布局检查、海报坐标 |
| `art-library/standards/tokens.json` | 色板、三站专色、八张海报配色、切角、动效时长与弹簧采样 |
| `art-library/standards/tokens.css` | token 的 CSS 写法（字体、变量、切角、ease、reduced-motion） |
| `art-library/standards/component.css` | 按钮/工具/标题/标签/纸片的独立示例 |
| `art-library/standards/measurements.json` | 1600×1000 / 390×844 的实测布局样式，抽查间距与字号 |
| `art-library/README.md`、`README.md`、`docs/customize.md` | 内容结构、修改方法、素材与许可说明 |

## 图像参考（CC BY-NC 4.0；不要复制进商业作品）

| 文件 | 看什么 |
| --- | --- |
| `docs/images/route.webp`、`docs/images/cover.webp` | 封面构图、字标与白模遮挡关系 |
| `docs/images/stills/prints.webp` | 八张海报的整套视觉系统（纸/墨/强调色、标题、条码、元数据） |
| `docs/images/stills/nine.webp` | 九宫格接触印样与片尾排版 |
| `docs/images/stills/cutaway.webp` | 剖面制图：纸面、轴测切块、黄色切面、左侧读数与刻度 |
| `docs/images/stills/ridge-detail.webp` | 印刷式等高线、套印错位、暗底与信号黄 |
| `docs/images/dial.webp`、`docs/images/stills/dial-night.webp` | 转盘的圆环刻度、玻璃片、明暗切换 |
| `docs/images/parts.webp` | 白模展品 + 右侧编辑式说明 + 编号标注 |
| `docs/images/stills/snow-badge.webp` | 证件、吊绳、地形底纹与巨型字标的叠层 |
| `docs/images/plate.webp`、`docs/images/stills/plates.webp` | 取景器、四层底片、相纸白框 |
| `docs/images/stills/` | 直接浏览该目录，按需查证其他画面（九宫格、光圈、月相、车辙、过境、晨昏等） |

## 排版 / 版式代码

| 文件 | 看什么 |
| --- | --- |
| `src/base.css` | 字体声明、根 token、焦点、纸张底色、布局基础 |
| `src/wayfinding.css` | 顶栏、导航、页码/标签、标题与边角关系 |
| `src/atlas.css`、`src/landscape.css`、`src/screens.css` | 首页/Hero、影像版式、项目页 |
| `src/compass.css`、`src/flight-deck.css`、`src/rotor.css` | 转盘导航、环形刻度与翻页 |
| `src/printworks.js` | 八张海报的 500×700 三版结构、标题拉长、条码/十字/套印、文案 |
| `src/print-export.js` | 整张 SVG/PNG 导出与图层合并 |
| `src/ideas.js`、`src/paper-rack.js` | 海报墙交互、动效与输入 |
| `src/kinetics.js` | 解析弹簧、五类 ease、`runner`（按需帧） |
| `src/app.js` | hash 路由、dialog/inert、键盘/滚轮、减少动态与状态广播 |
| `src/runtime.js` | 音效、视差、设置存储、按需脚本加载 |
| `src/manual.js`、`src/page.html` | 可访问性写法、aria、键盘指南、图标插入 |

## 跳脱几何与颜色（补充 `references/geometry-color.md`）

| 文件 / 位置 | 能学到什么 |
| --- | --- |
| `src/atlas.css:192-194` | 三张场景票卡用 `rotateX/Y/Z` 倾斜叠放（-7° / -1° / +5°） |
| `src/atlas.css:58,106,120` | 大窗口斜切、标题角上的对位十字、条纹色块楔形 |
| `src/pass.css:120` | 旋转 9° 的异形证件与缺口 |
| `src/bench.css:55` | 撕纸/拼缝式的不规则裁切 |
| `src/press.css:163` | 山形/锯齿剪影 `clip-path` |
| `src/log.css:234` | 被旋转 -22° 的背景拓扑图 |
| `src/compass.css:37-52` | 切角导航、箭头/三角指针、黄色小标记 |
| `docs/images/stills/pass-control.webp` | 三张海报旋转叠压、钢蓝/黄/红/米白整版撞色 |
| `docs/images/stills/prints.webp` | 八张印样的纸/墨/专色组合与大幅裁切字 |
| `docs/images/stills/nine.webp` | 阴影字标与卡片背后的幽灵大字 |
| `docs/images/art-library/home.webp` | 纸白首页上的巨大黄日、白模压住标题、统计数字与色块标签 |
| `docs/images/stills/plates.webp` | 四片透明图层透视排列、虚线框与编号 |

## 3D / 着色器 / 程序化美术

| 文件 | 看什么 |
| --- | --- |
| `src/models/frame.js`、`tape.js`、`node.js`、`rover.js`、`orrery.js` | 五件展品的程序化建模、装配树、材质命名与部件逻辑 |
| `src/models/optics.js`、`glazing.js`、`tape.js`、`paper-web.js` | 镜片/镀膜、玻璃、卷盘、纸带的几何与着色 |
| `src/models/light-tent.bake` | 烘培灯棚数据（544 KB），配 `src/tent-data.js` 使用 |
| `src/solids.js` | 建模助手：box/cyl/ball/lathe/tube/plate、几何缓存 |
| `src/worklight.js` | 灯棚、方向光、阴影、材质表面微纹理 shader 注入 |
| `src/architecture/ambient.js` | 体素化外壳 + 3D 纹理的接触遮蔽 |
| `src/architecture/diorama.js` | 三站白模总图、阴影、相机、剖切分离、纸面/墨线后期 `createInkLayer` |
| `src/architecture/station.js`、`coast.js`、`array.js` | 三站建筑的程序化几何 |
| `src/architecture/stratum.js`、`strata.js`、`pigment.js` | 地形层、3D 纹理、铁轨/道路材质 |
| `src/surface.js` | 点云采样与扫描 shader、材质识别 |
| `src/relief.js`、`relief-render.js`、`relief-worker.js` | 地形浮雕/等高线的 Worker WebGL/2D 回退 |
| `src/renderer.js`、`recorder-render.js` | 展台与记录仪的引擎、弹簧相机、部件分解/聚焦 |
| `src/studio.js` | Worker/OffscreenCanvas 初始化、主线程回退、消息桥 |
| `src/engines.js`、`tools/build.mjs` | 打包方式（Three.js 与引擎一起进 `studio.js`） |
| `src/region*.js`、`src/altitude.js` | 高度场、等高线、地形采样（三维/2D 共用） |
| `src/relief-worker.js`、`tools/paper.mjs`、`src/paper-rack.js` | 纸面网点/颗粒/遮罩的程序化生成与使用 |
| `tests/mechanics.mjs`、`tests/structures.mjs`、`tests/survey.mjs` 等 | 3D 几何/装配/视线的数值验证方法 |

## 工具与测试（可借用的工程方法）

| 文件 | 看什么 |
| --- | --- |
| `tools/build.mjs`、`tools/site.mjs`、`tools/pack.mjs`、`tools/release.mjs`、`tools/pages.mjs` | 原生 JS 的打包、单文件导出、发布白名单与隐私隔离 |
| `tools/photo.mjs` | 图片旋转/裁切/去 EXIF/统一 WebP |
| `tools/art/*.mjs`、`tools/art/prepare.py` | 资源库构建、ZIP 安全检查、SHA-256 校验 |
| `tests/run.mjs`、`tests/browser.mjs`、`tests/pages.mjs`、`tests/release.mjs` | 逻辑/UI/布局三组测试，离线与发布检查 |
| `.github/workflows/pages.yml` | 固定 SHA 的 Actions、最小权限、Pages 部署 |

## 快速重读顺序

1. `art-library/DESIGN.md` → 2. `art-library/standards/tokens.json` → 3. `docs/images/stills/prints.webp` 和 `cutaway.webp` → 4. `src/base.css` + `src/printworks.js` → 5. `src/architecture/diorama.js` + `src/worklight.js` + `src/surface.js`。

如果要直接在源项目上扩展：先读 `docs/field-guide.md` 与 `docs/customize.md`，运行 `npm start`（或双击项目根目录的 `启动.cmd`），改 `site.config.json` 后用 `npm test` 检查。

---

## B 方向：Arknights: Endfield 本地研究（只用于学习，不随 skill 分发）

游戏安装目录：`D:\mrfzzmd\Hypergryph Launcher\games\Arknights Endfield`。
研究副本：`D:\DSH workspace\_endfield\`；工具源码：`EndfieldStudio/`（[EIHRTeam/EndfieldStudio](https://github.com/EIHRTeam/EndfieldStudio)，本地用 .NET 9 构建）。VFS `codeVersion 5`，version `28793826`。
以下均为**学习材料**；游戏美术、Logo、角色、字体、模型版权归 Hypergryph，不要打包进交付物。

| 本地路径 | 内容 / 能学到什么 |
| --- | --- |
| `ui_extract/` | 23,260 张 UI 图像（23,258 个文件，8.38 GB）：`loading/`（加载相关图标/条）、`background/`（含 69 张 loading key art，多为 2640×1920）、`icon/`（4,237）、`item/`（4,099）、`weapon/`（351）、`decoration/`（4,253）、`button/`（292）、`common_ui/`（112）、`ui/`、`title/`、`progress/` 等 |
| `lua_dump/Lua/Data/LuaScripts/UI/Panels/Loading/LoadingCtrl.lua` | 加载面板：Logo、tips、背景/遮罩 sprite、每帧读 `levelLoader.progress`、退出动画回调、额外加载系统阻塞 |
| `lua_dump/Lua/Data/LuaScripts/UI/Panels/BlockGlitchTransition/BlockGlitchTransitionCtrl.lua` | 抓屏 → RenderTexture → RawImage → 块状故障材质 + 音效；输入阻断 |
| `lua_dump/Lua/Data/LuaScripts/UI/Widgets/SweetPieLoadingMask.lua` | 帧图序列、随机 sequence、frameDuration、恢复播放、截图模糊 |
| `lua_dump/Lua/Data/LuaScripts/UI/Panels/CommonMask/CommonMaskCtrl.lua` | 黑/白/AlphaBlock/SweetPie 遮罩类型；加载关闭时避免重复淡入；自定义加载遮罩 |
| `lua_dump/Lua/Data/LuaScripts/Common/Core/UIManager.lua`、`UI/Panels/Base/UICtrl.lua`、`Common/Core/UIWidgetBase.lua` | 面板 `animationWrapper`、in/out、回调、DOTween 的使用方式 |
| `lua_dump/Lua/Data/LuaScripts/Const/UIConst.lua` | `UI_LOADING_BG`、`SweetPie` 自定义加载配置、面板播放动画枚举 |
| `lua_dump/Lua/Data/LuaScripts/UI/Panels/PanelConfig.lua` | Loading / TeleportLoading / BlockGlitchTransition / MapTransitionMask 等面板配置 |
| `table_dump/Table/LoadingConst.json`、`LoadingTypeTagTable.json`、`LevelLoadingTable.json`、`LoadingTipsTable.json` | 加载背景按目的地/类型分组、tips 表、默认背景 |
| `transition_extract/` | 加载/切换相关 bundle 的子资产：NOW LOADING / TIPS 文字图、旋转加载图标、`common_wipes`、`deco_loading_*` 等；`_index.jsonl` 里多为 prefab 的 indexed 记录 |
| `study_sheets/` | 本次研究的 contact sheets：loading 场景、图标、按钮/通用 UI、转场子资产等（不要放进对外交付） |
| `manifest_dump/Data/Bundles/Windows/manifest.hgmmap` | 已解密的 BundleManifest；资产路径 → bundle 的映射可用 `parse_manifest.py` 读取 |
| `_endfield/EndfieldStudio/README.md` | 工具限制：VFS 解密、UnityFS、Texture2D、USM/audio、ACL 压缩 AnimationClip 未完整解码等 |

**继续研究时的顺序**：
1. 先用 `study_sheets/` 看整体设计，再用 `lua_dump` 的 `LoadingCtrl`、`SweetPieLoadingMask`、`BlockGlitchTransition`、`CommonMaskCtrl` 对照实现；
2. 需要加载屏/图标原图时再查 `ui_extract/`；截图与原图只做分析，不进入交付；
3. 需要做浏览器/PPT 样例时，用本 skill 的原创资产与 token 重制（`loading-scene-a.png`、`loading-scene-b.png`、`steel-bg-icons.jpg`、`steel-bg-scope.jpg`、`endfield-icons/`、`field-terminal.glb`、`slide-template-endfield.pptx`）；钢蓝 `#50798F` / `#6694AE` 与平面语言受用户提供的 Endfield 参考图启发，参考图本身不打包；
4. 如要重新解包，可用 EndfieldStudio CLI（`list` → `extract` → `dump` → `original`）；不要将解包产物或官方字体随包分发。

