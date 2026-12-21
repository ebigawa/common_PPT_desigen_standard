# 网页制作手册

> 目标：做出“工业制图 + 编辑设计 + 丝网印刷 + 白模”气质的静态网站或产品页，而不是又一个 SaaS 落地页。
> 配套：`assets/yhmx-tokens.css`（变量与基础组件）、`assets/starter-web.html`（单页示例）、`assets/fonts/`（OFL 字体）。
> 先读 `references/design-language.md` 与 `references/geometry-color.md`；3D 详见 `references/three-d.md`。
> **本 skill 以 PPT 为第一交付物**；网页是可选的交互伴页。A/B 共用同一套纸白/墨/信号黄/钢蓝 `#50798F` / `#6694AE` 与字体、几何。此手册主要覆盖 **A · Field Notes** 的网页骨架；若做 **B · Field Terminal** 网页：参考 `references/endfield-study.md` 的加载/切换/图标研究，用同一套钢蓝/纸白配色与圆形/轨道/HUD 语法，不要沿用旧 B 的深底霓虹色；加载/切换可参考 `SweetPie` 序列帧、截图模糊、圆形遮罩与块状故障分析。PPT 仍是主交付，网页作为伴页或交互原型。

---

## 1. 技术基线

- 原生 HTML + CSS + 少量原生 JS 即可；不强制框架。需要组件化时用你熟悉的框架，但保留 token 层。
- 字体从 `assets/fonts/` 本地加载，不要依赖外部 CDN；`@font-face` 写法见 `assets/yhmx-tokens.css`。
- 颜色、字体、切角、动效曲线全部走 CSS 变量；不要在页面里散落 hardcode 色值。
- 所有图片走本地路径；准备 WebP/AVIF 与 1x/2x/移动端变体。
- 若做 3D，Three.js 放在独立脚本里按需加载；首屏先用静帧。
- 支持现代浏览器（ES2021+）；不支持的旧浏览器至少保证文本与图片可读。

---

## 2. 设计 token（来自源站，已整理进 `assets/yhmx-tokens.css`）

```css
:root{
  --yh-paper:#f5f5f3; --yh-ink:#171819; --yh-white:#fff;
  --yh-yellow:#e9dd3e; --yh-yellow-bright:#ffef00; --yh-muted:#777a7d;
  --yh-band-1:#e9dd3e; --yh-band-2:#7ddeee; --yh-band-3:#ff6947;
  --yh-font-display:"Anybody","Arial Black",Arial,sans-serif;
  --yh-font-mono:"Martian Mono",Consolas,"Courier New",monospace;
  --yh-font-zh:"FieldSC","Noto Sans SC","PingFang SC","Microsoft YaHei",sans-serif;
  /* 跳脱页的整版场色与专色（完整表见 references/geometry-color.md） */
  --yh-cobalt:#50798f; --yh-cobalt-ink:#eef1e9; --yh-steel-lt:#6694ae; --yh-steel-signal:#79aac3; --yh-lime:#efff40;
  --yh-deep:#10202b; --yh-mint:#d9eeed; --yh-gold:#ffc337;
  --yh-red:#ff5337; --yh-orange:#fc4d27;
  --yh-edge:clamp(20px,3.6vw,90px);
  --yh-pad:clamp(24px,5.4vw,128px);
  --yh-cut-action:polygon(0 0,100% 0,100% 72%,92% 100%,0 100%);
  --yh-ease-settle:cubic-bezier(.18,.76,.19,1.1);
}
```

字体使用规则：`--yh-font-display` 用于大写英文、巨型数字、编号；`--yh-font-zh` 用于中文标题/正文；`--yh-font-mono` 用于标签、读数、单位。正文 16px/1.45、字重 500；标题 900 字重、字距 −0.03 至 −0.05em。

---

## 3. 页面骨架

```
<header>   细线栏：品牌记号 / 导航 / 页号或时间
<main>
  <section class="hero">          一个主张 + 一张主权重视觉 + 一个主动作
  <section class="principles">    三条原则（纸/线/信号）
  <section class="exploded">      深色面板：拆解图/机制/3D 静帧 + 标注
  <section class="plates">        （可选）跳脱区：整版换色 + 大圆 + 旋转叠压的海报
  <section class="readout">       2–4 个真实数字 + 刻度
  <section class="case">          （可选）印样式案例/卡片
  <section class="closing">       一句结束语 + 行动/联系
</main>
<footer>   来源、许可、字体、年份；少量元数据
```

- 一页只保留一个主要视觉焦点；不要每段都做卡片。
- 首屏不超过一个 H1；每个 section 有独立 h2；标题层级连续。
- 导航项少而明确（4–6 个）；用锚点或独立页面都可以。
- 内容先写好再做版式；不要把 lorem ipsum 留到上线。
- **节奏**：首屏、一个深色特征区、印样/案例区或收尾可以“跳脱”；中间的原则/正文/读数保持纸白安静的仪表模式。一个页面 1–2 个跳脱区即可，不要让所有 section 都换底色。

### 推荐尺寸

| 断点 | 行为 |
| --- | --- |
| ≥ 1200px | 12 栏网格；左右边距 5.4vw（封顶 128px）；首屏左右不对称 7:5 |
| 761–1199px | 8 栏；标题缩小；三栏改两栏 |
| ≤ 760px | 单栏；页边 `--yh-edge`；导航变底部/抽屉；触控目标 ≥ 44px |
| 横屏矮屏（max-height 470px） | 压缩上下留白；首屏标题与图并排 |

源站手机样张 390 × 844：顶部导航高约 44px，主动作高约 45px，主要留白 `--top: 18–25px`。把你的页面放在 1440×900、1280×720、390×844、844×390 下各看一遍。

---

## 4. 版块配方

### 4.1 Hero（封面）

- 用 CSS Grid：左 7 列文字，右 5 列视觉；右侧图片/示意图出血到右边缘。
- 左：9pt 等宽 `kicker` → 超大展示标题（中文 56–88px / 英文 90–150px clamp）→ 1–2 行中文说明 → 主按钮 + 幽灵按钮。
- 标题可以拆成两行：第二行前面或后面叠一块黄色块（`.yh-mark`），或压一条 8–12px 黄色下划线。
- 右侧：白模静帧 / 地形示意图 / 影像；叠细轨道椭圆、刻度环、对位十字；避免把图片放进圆角卡片。
- 背景：`--yh-paper`；可加低透明度网点（`.yh-dotgrid`）。不要用大渐变或模糊色块。
- 需要跳脱时：整版换成钢蓝/墨黑/全黄/米白；标题放大出界裁掉 20–30%；右侧一个巨大实心圆或轨道越过 section 边缘；让主图遮住标题一角。导航、主按钮、说明仍保持清晰。
- 首屏视觉若为 3D：先渲染静帧 `<img>` 并设 `width/height`；WebGL canvas 在 ready 后淡入；不要阻塞文本渲染。

```html
<section class="hero">
  <div class="hero-copy">
    <p class="yh-rule">FIELD NOTES / 001</p>
    <h1 class="yh-title"><span class="yh-mark">现场手册</span></h1>
    <p class="yh-copy">把网页当作一件可翻阅、可拆装、可付印的现场工具。</p>
    <a class="yh-button" href="#principles">开始阅读 <span aria-hidden="true">→</span></a>
  </div>
  <div class="hero-visual" aria-hidden="true">…</div>
</section>
```

### 4.2 三栏原则 / 三站对照

- 用 3 列 CSS Grid；列间只放 1px 细线或留白，不要每列套卡片。
- 每列：0.12–0.2in/8–12px 高的专色条 → 大编号（64–96px，展示字）→ 等宽英文标签 → 24–28px 中文标题 → 2–3 行正文。
- 在底部放一条贯穿的横线/刻度尺，左端和右端各放一个等宽元数据。三列的底边对齐。
- 移动端顺序堆叠，专色条改为左侧 4px 竖条。
- 颜色只是辅助：每列同时有编号与文字，不要只靠颜色区分。

### 4.3 拆解/机制（深色面板）

- 全宽深墨底 `#171819`，内部仍用同一 12 栏网格；文字 `#F5F5F3`，次级文字 `#BEC8CE`。
- 左侧 4–5 栏：kicker、标题、说明、一个按钮/分段切换。右侧 7–8 栏：轴测层叠图或白模静帧。
- 标注：01/02/03 细边框小标签 + 0.75px 引线；编号用等宽；引线尽量水平/垂直折线，不画曲线。
- 交互版可做一个“合成/拆开”切换按钮：`aria-pressed` 同步；层用 `transform: translate` 与 `--yh-ease-settle` 约 520ms；减少动态时立即切换。参考 `assets/starter-web.html` 的实现。
- 背景可加极低透明度的刻度环/等高线；不要压过文字。

### 4.4 读数（Readout）

- 大数字用 `font-variant-numeric: tabular-nums`，单位用小号等宽并底部对齐；主数字 120–240px（clamp），标签 10–12px。
- 下方用 CSS 制作刻度尺：重复线性渐变做刻度，或用 border + repeating-linear-gradient；当前值用 4–6px 黄色短条。
- 数字必须来自真实数据；加一行 `SOURCE / 2026` 或说明；不要伪造进度条。
- 需要图表时，优先用 SVG 线图/点图：0.75px 线、纸白背景、墨色数据、一个黄色当前点；去掉默认网格和圆角柱。

### 4.5 印样卡片 / 案例

- 卡片：纸色背景、1px 细边、短阴影（`--yh-depth`）、直角；内部是“海报式”层级：顶部系列码 + 大标题/大字母（可被图片遮挡）+ 底部小字 + 条码式竖条。
- 套印错位：用 `::before/::after` 或 `text-shadow` 给大标题加 2–4px 的青色/红色偏移；只用于展示性文字，正文不用。
- 悬停只做轻微上移/阴影加深/色块翻转，不做 3D 翻转或放大镜；过渡 200–300ms。
- 卡片最多 3 张并排；也可以让它们**旋转叠压**（−7° / +2° / +7°，互相遮挡 10–20%，下方短阴影）；移动端横滑、单列或把旋转减到 ±3°。
- 做叠压时用一层 `overflow:hidden` 的 stage，卡片 `transform-origin` 设在靠近底部，悬停时只再张开 2–3°；不要把正文放在旋转卡片里。

### 4.6 过程轨道 / 页脚

- 轨道：一条 1px 横线 + 等距节点；当前节点用黄色实心圆/方块和一条竖向延长线；标签在下方，等宽编号在上。
- 移动端改成竖向轨道，线在左、内容在右。
- 页脚：一条细线、左侧项目/版本/年份、右侧字体与图片来源；可以放一个巨型幽灵字或 01–08 的页码；可用深色底收尾。
- 不要伪造版权或作者；把自己的来源/许可写清楚。

### 4.7 印样/跳脱区（整版换色、大圆、旋转纸片）

这是让网站记住“YHMX 味”的区域，放在首屏之后或案例之间。整个子站页面 1–2 个即可。

- **整版换色**：整个 section 换成钢蓝 `#50798F`/墨黑 `#181A1D`/全黄 `#E9DD3E`/米白 `#F3F2E9`；标题、正文反色；内部继续沿用同一套边距、页眉、编号。不要把文字放在中低对比的色块上。
- **钢蓝区不能纯色平涂**：大面积钢蓝 section 必须像参考图那样有设计——低对比幽灵字、奶油轨道弧/星、细网格/半调、深蓝切片/叠层至少叠三层；可直接使用 `assets/steel-bg-*.jpg` 作为背景，或以 CSS 网格/径向渐变/伪元素自建同类构图。小面积信号钢蓝可以相对实色。不要整屏只铺一个 `#50798F`。
- **大圆/轨道**：用 `::before` 或一个真实 `<svg>` 画直径超过 section 高度的圆/刻度环/椭圆；用 `overflow:hidden` 裁掉出界部分；圆放在内容后面（z-index），不要压住正文。不要用柔边渐变做“光晕”。
- **旋转叠压的海报**：3 张卡片（黄/墨/奶油或黄/墨/蓝），每张有巨大字母、顶部系列码、底部小字/条码；CSS 旋转与阴影见 `references/geometry-color.md`。整组 `aria-hidden="true"` 作为视觉，文字信息用旁边可读的图例提供。
- **裁切大字**：`overflow:hidden` 容器 + 字号 150–300px + 负 margin，让字从边缘出血；只留一个可读词，不要把正文裁掉。
- **异形剪裁**：斜切色块、缺口票券、山形剪影用 `clip-path`（示例见 `references/geometry-color.md`）；不要叠加三种以上形状；保持一个水平基准线/对齐锚点。
- **移动端**：减少旋转（≤3°）、缩小圆、把海报堆改单卡/横滑；stage 的高度要保证内容不被裁切；任何从边缘出血的元素都不能造成 `scrollWidth > innerWidth`。
- **可访问性**：装饰性形状/卡片用 `aria-hidden`；菜单与正文仍用普通文本；卡片若承载真实案例，改成可聚焦的链接并给标题；不要用 hover 才能看到关键信息；悬停张开不是唯一交互。

---

## 5. 组件

### 按钮

- 主按钮：`class="yh-button"`，黄底墨字、右下切角、至少 44px 高；一个屏幕最多一个主按钮。
- 幽灵：`class="yh-button yh-button--ghost"`；用于次级动作，hover 反转。
- 工具：`class="yh-tool"` 44×44，用 SVG 图标 + `aria-label`；选中用 `aria-pressed` 反转。
- 文字链接：墨色下划线（不是黄色）；hover 时可用黄色底块。不要给链接加渐变或阴影。

### 标签 / 页眉

- `.yh-kicker` / `.yh-tag` / `.yh-rule`；全大写、等宽、字距 +6–10%。
- 页眉：左侧品牌记号（自己的符号，不用 YHMX 字标），中间导航，右侧 `SHEET 01 / 04` 或时间；底边 1px 细线。
- 导航当前项用 2px 黄色下划线或黄色块；不要用圆角胶囊。

### 图标

- 32×32 网格，线宽约 2.7（24 视口则约 1.8–2.2）；端点与拐角按风格统一；`fill="none" stroke="currentColor"` 或实心几何。
- 图标旁必须有文字或 `aria-label`；纯装饰图标 `aria-hidden="true"`。
- 不做彩色渐变图标、不从外部图标库随机混搭多种线宽。

### 输入与对话框

- 输入：纸白底、1px 细边、等宽标签；聚焦 `outline:3px solid #0080af; outline-offset:3px`；错误用文字说明，不只靠红色。
- 对话框用原生 `<dialog>` + `showModal()`；打开时锁焦点，关闭后把焦点还给触发元素；Esc 关闭；点击遮罩关闭要小心误触（可只在点击起点与终点都在遮罩时关闭）。
- 状态提示用 `role="status"` / `aria-live="polite"`；错误用 `role="alert"`。

---

## 6. 动效与交互

- 默认让页面“静止也可读”；动效只是解释状态变化。
- 时长：微交互 180–280ms；主要揭示 400–550ms；不要超过 600ms。
- 曲线用 `--yh-ease` / `--yh-ease-settle` / `--yh-ease-glide`；拖拽回弹可用 `--yh-ease-snap`。
- 只动 `transform`、`opacity`、`clip-path`；不要动 `width`、`height`、`top/left`、字体大小。
- 首屏入场：标题/主图轻微上移+透明度（≤500ms），不要逐字打字机、飞舞粒子、鼠标跟随大光斑。
- 滚动触发：每个 section 一次轻微显现；如果页面很长，用 `IntersectionObserver`，进入视口才启动；减少动态时不做。
- 拖拽/3D：松手保留速度，短时惯性后回稳；反向操作接续当前速度；当 `pointerType === 'touch'` 时关闭视差。
- 页面隐藏、弹层打开、3D 不可见时暂停 rAF 和动画。
- 提供“减少动态”响应：`@media (prefers-reduced-motion: reduce)` 下取消动画、视差与自动播放；必要时直接跳到终态。
- 不要自动播放有声音的内容；如提供声音，默认静音并由用户显式开启。

---

## 7. 3D 集成

完整配方见 `references/three-d.md`。网页部分的要点：

1. **结构**：`three.js` 作为可选模块，懒加载；首屏永远先有静态图/文本。
2. **相机**：正交相机（白模/轴测）或小 FOV 透视；不要 120° 广角；限制自动旋转，交互后停止。
3. **光照**：环境光 + 暖主光 + 冷补光；真实阴影；白/灰哑光材质 + 一个强调色。
4. **交互**：拖拽旋转、滚轮/双指缩放、键盘操作、按钮分解；所有交互有静态/减少动态版本。
5. **降级**：检测 WebGL2/OffscreenCanvas；无上下文、初始化失败、上下文丢失时显示 `<img>`/六面图/线稿，并提供文字说明。
6. **性能**：DPR 上限约 2；画布尺寸限制约 2.7MP；`requestAnimationFrame` 按需；不在滚动时同时开多个 WebGL 视图。
7. **可访问性**：canvas 给 `aria-label`/说明；不把关键信息只放在 3D 里；键盘可操作；`prefers-reduced-motion` 关闭自动旋转。
8. **离线**：如要支持 `file://`，把依赖、字体和模型数据放进本地打包；不要依赖 CDN。
9. **版权**：模型/贴图/环境图用自己的或已授权的；不要把 YHMX 的具体场景模型/渲染图直接装进自己的商业站。

---

## 8. 无障碍

- 页面有 `lang`，标题层级连续；主内容 `<main>`；导航 `<nav aria-label>`；页脚 `<footer>`。
- 跳过导航链接；键盘可到达所有交互；`:focus-visible` 3px 青色轮廓（或墨色）；不要 `outline:none` 而无替代。
- 色彩对比：正文/标题用墨色；灰字仅作辅助；黄色不做纸白上的小字；选中状态同时用体量/下划线/位置变化。
- 图片：内容图写 `alt`；纯装饰图 `alt=""` / `aria-hidden="true"`；图标按钮写 `aria-label`。
- 自定义控件：滑杆用 `role="slider"` + `aria-valuemin/max/now/valuetext`；切换按钮用 `aria-pressed`；折叠用 `aria-expanded`/`aria-controls`。
- 表单：可见 label；错误说明文字；不要只用红色；输入区焦点顺序合理。
- 动效：尊重 `prefers-reduced-motion`；不要自动循环闪烁；闪光/闪烁不超过安全频率。
- 触控：主要目标 ≥ 44×44 CSS px；相邻目标留 8px 以上；横屏与软键盘遮挡要测试。
- 文本可缩放：用 rem/clamp，不用固定像素容器锁死文字；200% 缩放不横向溢出。

---

## 9. 性能预算（建议）

| 资源 | 建议预算 |
| --- | --- |
| 首屏 HTML+CSS | < 120 KB（gzip 前）；CSS 合并、压缩 |
| 首屏 JS | < 150 KB（gzip 前）；3D/动画模块懒加载 |
| 首屏图片 | 主视觉 ≤ 300 KB（WebP/AVIF，按断点出图） |
| 字体 | 只加载实际使用的字重/子集；`font-display:swap`；预加载最多 1 个关键字体 |
| 3D | 首屏不加载 Three.js；进入交互区或点击后加载；静态图先行 |
| 动效 | 仅 transform/opacity/clip-path；减少绘制区域 |

实践：

- 所有 `<img>` 设 `width`/`height` 或 `aspect-ratio`，避免 CLS；首图不懒加载，其余 `loading="lazy"` + `decoding="async"`。
- 用 `srcset`/`sizes` 提供 1x/2x/移动端裁切；不要把 4.4MP 原图无条件 `preload` 到所有路由。
- 用 `font-display:swap`；字体子集化（如 Noto Sans SC 用子集）；不要把 300KB 中文字体当作 tiny webfont。
- 合并 CSS（多个 `<link rel=stylesheet>` 会阻塞渲染）；生产构建给静态资源加内容哈希。
- 避免无意义的第三方脚本、分析、图标库、滚动库；页面本身就能工作。
- 3D：`renderer.setPixelRatio(Math.min(devicePixelRatio, 2, Math.sqrt(2.7e6/(w*h))))`；只在可见时渲染；几何/材质缓存与释放。

---

## 10. 可复用实现片段

### 10.1 站点页头

```html
<header class="site-head">
  <a class="brand" href="#top" aria-label="返回首页">
    <svg class="brand-mark" viewBox="0 0 32 32" aria-hidden="true">…</svg>
    <span class="yh-mono">FIELD NOTES</span>
  </a>
  <nav aria-label="主导航">
    <a href="#principles" aria-current="page">原则</a>
    <a href="#structure">结构</a>
    <a href="#readout">读数</a>
  </nav>
  <p class="yh-mono">SHEET 01 / 04</p>
</header>
```

```css
.site-head{display:grid;grid-template-columns:1fr auto 1fr;align-items:center;
  gap:24px;padding:14px var(--yh-edge);border-bottom:1px solid var(--yh-rule);}
.site-head nav{display:flex;gap:28px;font:600 13px/1 var(--yh-font-zh)}
```

### 10.2 三栏对照

```css
.stations{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));}
.station{padding:0 clamp(16px,2.4vw,40px);border-left:1px solid var(--yh-rule);}
.station:first-child{padding-left:0;border-left:0}
.station[data-tone="1"]{--band:var(--yh-band-1)}
.station[data-tone="2"]{--band:var(--yh-band-2)}
.station[data-tone="3"]{--band:var(--yh-band-3)}
.station::before{content:"";display:block;height:10px;background:var(--band);margin-bottom:22px}
@media (max-width:760px){
  .stations{grid-template-columns:1fr}
  .station{padding:24px 0;border-left:0;border-top:1px solid var(--yh-rule)}
  .station::before{width:64px;height:6px;margin-bottom:14px}
}
```

### 10.3 印刷错位大字（只用展示性文字）

```css
.underprint{font-weight:900;font-stretch:118%;letter-spacing:-.045em;color:#ffe000;
  text-shadow:3px 3px 0 #00b8c4,-2px -2px 0 #ff4b27;}
```

### 10.4 拆开/合拢切换

```html
<button class="yh-button" id="explode" aria-pressed="false">拆开结构 <span aria-hidden="true">↓</span></button>
<svg class="stack" data-open="false" aria-labelledby="stack-title">
  <title id="stack-title">三层结构示意图</title>
  <g class="layer layer-1">…</g><g class="layer layer-2">…</g><g class="layer layer-3">…</g>
</svg>
```
```css
.layer{transition:transform 520ms var(--yh-ease-settle)}
.stack[data-open="true"] .layer-1{transform:translateY(-72px)}
.stack[data-open="true"] .layer-2{transform:translateY(10px)}
.stack[data-open="true"] .layer-3{transform:translateY(78px)}
@media (prefers-reduced-motion:reduce){.layer{transition:none}}
```
```js
const btn = document.querySelector('#explode')
const stack = document.querySelector('.stack')
btn.addEventListener('click', () => {
  const open = btn.getAttribute('aria-pressed') !== 'true'
  btn.setAttribute('aria-pressed', String(open))
  stack.dataset.open = String(open)
})
```

---

## 11. 交付前检查

- [ ] 1440×900、1280×720、390×844、844×390 下无横向溢出；首屏标题不被裁切。
- [ ] 打开 `prefers-reduced-motion` 后无自动动画/视差/自动旋转；内容完整。
- [ ] 关闭 WebGL/Worker 后仍能阅读并与主要按钮交互；3D 有静态回退。
- [ ] 所有交互可用键盘到达；焦点可见；打开/关闭对话框后焦点回到触发点。
- [ ] 页面只有一个 H1；标题层级连续；svg 图标有 `aria-hidden` 或标签；按钮有名称。
- [ ] 没有外部字体/CDN/追踪脚本（除非明确需要并获许可）；断网打开也可用。
- [ ] 图片有尺寸，关键图片不懒加载；无 4MP 图对全路由预加载。
- [ ] CSS 变量统一；没有散落硬编码的 `#fff` 卡片和圆角阴影；安静区信号黄面积受控，跳脱区主色场明确且不连续超过 1 个 section。
- [ ] 有 1–2 个跳脱区（整版换色/大圆/旋转纸片/裁切大字），每区一个几何主角；去掉动画/在减少动态模式下构图仍成立。
- [ ] 旋转卡片/出血形状没有造成横向滚动；移动端旋转减小或改单卡；装饰性 visual 有 `aria-hidden`，关键信息不只在 hover 里。
- [ ] 深色/彩色场上的正文和按钮做过对比度检查；黄/青/黄绿没有被拿来当纸白上的小字。
- [ ] 文案无占位符、无假数据；来源与许可写清。
- [ ] 未使用 YHMX 的字标/证件/场景成图/海报成图作为自己的品牌或商业素材；字体 OFL 文本随附。

> 单页示例：`assets/starter-web.html`。它是一个可直接开的静态页面，包含页头、Hero、三栏原则、深色拆解交互、印样叠压区、读数与页脚，可用来对照本文的规则。
