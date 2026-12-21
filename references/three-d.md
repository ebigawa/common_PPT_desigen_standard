# 3D 实现拆解与复用配方

> 研究来源：`src/models/*.js`、`src/architecture/*.js`、`src/solids.js`、`src/worklight.js`、`src/kinetics.js`、`src/studio.js`、`src/renderer.js`、`src/surface.js`、`src/relief*.js`、`src/engines.js`、`tools/paper.mjs`。
> 关键数字来自测试输出：五件展品各有约 12.2 万点云；几何顶点约 12 万（地月仪）到 40 万（巡视车）。
> **统一输出说明**：本 skill 输出的信号黄已软化为 `#E9DD3E`（原 `#FFEF00` 仅作高能备选）；蓝色 accent 统一采用用户提供的钢蓝 `#50798F` / `#6694AE`，高能替代色 `#79AAC3`。

YHMX 的三维不是“导入现成模型再打灯”，而是**用代码现场建造一套可交互的建筑白模与机械展品**。它追求的不是写实，而是“印刷出来的工程模型”：白/灰哑光体块、柔和棚光、接触暗部、细线标注、一个信号色，以及纸面/油墨式的后期。

---

## 1. 实现总览

| 环节 | 源站做法 |
| --- | --- |
| 引擎 | Three.js 0.187，WebGL2；`dist/studio.js` 用 esbuild 把 Three.js 与引擎一起打包，`globalName: Rendering`，再注入 Worker 代码 |
| 模型来源 | 全部程序化生成。`src/solids.js` 封装 `box/cyl/ball/lathe/tube/plate`；使用 `RoundedBoxGeometry`、`ExtrudeGeometry`、`LatheGeometry`、`TubeGeometry`、`RingGeometry`、`ShapeGeometry` 等 |
| 模型分组 | 每件展品按可拆部件分组（约 5 件器物、15 组子件），`group.userData.axis` 与 `travel` 记录分解方向；图纸、相机、材料都是建模时确定的语义参数 |
| 材质 | 以 `MeshStandardMaterial` 为主；材质名（`ivory`、`steel`、`titanium`、`brass`、`yellow`、`rubber`、`grip` 等）对应一套程序化表面参数。贴图多为 Canvas 生成（刻度、屏显、铭牌、字标），不是外部照片 |
| 光照 | `src/worklight.js`：压缩立方体灯棚 + 多盏方向光；`src/architecture/diorama.js`：半球光 + 暖色主光（带阴影）+ 冷色补光；ACES 色调映射 |
| 环境反射 | `src/models/light-tent.bake`（544 KB）在 `src/tent-data.js` 中解压成六面多级 mip 的 `CompressedCubeTexture`，作为 `scene.environment`。没有外部 HDR 文件 |
| 接触阴影 | `src/architecture/ambient.js` 将建筑外壳体素化为 160³ 单通道 3D 纹理；在片元着色器里沿法线三距离采样，压暗间接漫反射/镜面与直接光，得到白模接触暗部 |
| 纸面后期 | `src/architecture/diorama.js` 的 `createInkLayer`：场景先渲染到带深度纹理的 WebGLRenderTarget（最多 4x MSAA），再用全屏 `ShaderMaterial` 读取颜色+深度，生成墨线、套印错位、半调、纸面收边与剖切边 |
| 交互 | 拖拽旋转带惯性、弹簧回位；零件爆炸、单独聚焦、实体↔点云扫描、分层剖切、地月仪转动/月相、地图放大镜。全部经 Worker 消息驱动 |
| 相机 | 建筑总图用正交相机为主，局部用带偏轴投影的透视；展台用正交相机；通过弹簧控制缩放/平移/旋转；不做自由轨道相机 |
| 动效 | `src/kinetics.js` 的解析阻尼弹簧（`Spring`），按帧积分并保留速度；`spring.snap()` 用于减少动态/直接跳转 |
| 帧率 | 按需 `requestAnimationFrame`；只有弹簧在动或自动演示开启时才续帧；`reduced` 时不自动播放 |
| 线程 | `src/studio.js`：主线程创建离屏 canvas → `transferControlToOffscreen()` → Blob Worker 中运行同一份打包代码；失败回退主线程；再失败显示静态图 |
| 降级 | 首页白模、展品、记录仪都准备了预渲染 WebP（`media/models/*.webp`）与纸面/线稿/切片版本；无 WebGL 时切换为静态图片/六面视图。地形浮雕另有 2D 线绘回退 |
| 缓存管理 | 已构建的总图最多缓存 3 套，超出按最早创建淘汰并释放几何、材质、反射器、3D 纹理；点云重采样前释放旧几何 |

---

## 2. 建模方法

### 2.1 先做“零件”，再做“装配”

每件展品不是单个 mesh，而是带语义的装配树：

- 相机：镜组、光圈、机身、背屏等；可换镜头、收放光圈、翻转背屏。
- 磁带机：双卷盘、透明罩、导轮、纸带路径。
- 终端：天线、音量旋钮、电池仓。
- 巡视车：轮组、桅杆、太阳翼、车体、转轴。
- 地月仪：底座、月球臂、齿轮、月相盘。

每个零件有：

- 一个组（`T.Group`），组内网格共享一套材质与一个装配编号（`assemblyId`）；
- 分解方向（`axis`）和行程；
- 可选运动轴心、限位、相机取景参数；
- 语义化名称，供材质表面处理读取（如 `yellow` 材质更亮、更常做强调）。

> **可复用原则**：用“装配语义”而不是“几何语义”组织场景。这样爆炸、聚焦、扫描、标注、相机取景都能共享同一套数据。

### 2.2 程序化几何

常用手法：

- **RoundedBox / Box**：白模体块与外壳；`solids.js` 统一缓存几何，减少重复。
- **ExtrudeGeometry**：带孔的面板（终端面板、磁带机透明罩、地月仪齿轮）；用 `Shape` + `Path` 挖孔，少量 `bevel`。
- **LatheGeometry**：镜筒、转轴、灯罩等旋转体。
- **TubeGeometry + CatmullRomCurve3**：线缆、挂绳、导轨、圆环；闭合曲线用 `closed=true`。
- **RingGeometry / CylinderGeometry / TorusGeometry**：卷盘、刻度环、镜片座。
- **ShapeGeometry**：被剖切后的地形块；用真实高度场生成。
- **CanvasTexture**：把刻度、读数、标签画在 canvas 上，再贴到屏幕上或作为面板；所有屏幕内容即时可改。

### 2.3 地形与剖面

- 三站地形来自连续高度场（局部 129 × 129，全线 401 × 401），同一份采样同时服务三维地形、等高线图、剖面图和地图。
- 等高线不是贴图装饰，而是按高度切片采样得到的真实曲线；切片模式下把地形分成多层，拖动层间距使其沿一条斜向轴线展开。
- `tools/paper.mjs` 和纸面遮罩（半调、颗粒、边缘、山脊）由确定性的程序函数生成 WebP，再嵌入 `dist/paper.css`；连纸张纹理也是代码生成的，可复现。

### 2.4 点云展台

`src/surface.js` 的 `sampleSurface` 将每个零件按真实三角面积采样约 12.2 万个点，并写入：

- 位置、法线；
- `tint`（是否强调色 + 亮度扰动）；
- `assemblyId`（属于哪个装配组）。

扫描效果：片元/顶点根据世界高度阈值丢弃像素；阈值以下保留实体，阈值边缘发出黄色亮线，阈值以上混入点云；点云使用 `AdditiveBlending`、根据视角亮度与轮廓扰动成形。这里的视觉语言是**“把一个实体扫描成可拆解的档案”**，而不是通用的科幻全息。

---

## 3. 光照与材质

### 3.1 灯棚

- 使用一张预先烘焙好的“九面灯棚”环境立方图（六面、多级 mip、半浮点），将其设成 `scene.environment`，环境强度约 0.72。
- 主光为暖白方向光（`0xFFF7E9`，强度约 1.93），阴影视锥紧贴主体，`mapSize` 约 1536，PCF 阴影，`radius` 约 2.6，配合 `bias`/`normalBias` 避免自阴影。
- 另有冷色轮廓/补光（`0xD9E9FF`、`0xC9DFFF`、`0xFFEFCD` 等），强度低，形成哑光表面的体积感。
- 建筑总图另有半球光、暖主光（`0xFFF2DF`，约 2.366）与冷补光，2048 阴影贴图。

### 3.2 材质

- 主材质是 `MeshStandardMaterial`，粗糙度普遍偏高（0.6–0.9），金属度按材料区分（钢/钛/黄铜 0.3–0.9）。
- 表面微纹理通过 `onBeforeCompile` 注入：一张 512² 可平铺的 RGBA 程序纹理，R=细砂/颗粒，G=拉丝，B=起伏，A=握把颗粒。根据材质名配置不同强度，扰动法线、粗糙度与颜色。
- 白色模型不靠纯白，而靠粗糙度差异、接触阴影和金属高光区分材质。
- 标签、屏幕与印版使用 `MeshBasicMaterial` 或 Canvas 纹理，不受灯光影响，保证可读。
- 所有材质克隆后独立处理，避免多场景共用时互相污染（`worklight.install`）。

### 3.3 白模上的颜色策略（不是只有白）

原工程的三维“有颜色”，只是颜色被安排在材质和少量位置里。可以把它拆成四层：

1. **中性体块（70–85% 面积）**：象牙白 `#F1EFE8`、暖灰 `#B9B6AE`、冷灰 `#85919B`、深灰 `#20242A`。不是纯白——靠粗糙度、接触阴影和不同灰度区分表面。
2. **金属（10–20%）**：铝 `#85919B`、钢 `#485765`、钛 `#585765`、黄铜 `#F6A835`、金色 `#FFC337`。金属度 0.3–0.9、粗糙度 0.11–0.48；高光窄而亮，和哑光白形成对比。黄铜/金是原工程机械件里最有辨识度的高饱和色。
3. **深色/透明件（5–15%）**：太阳能板/镀膜海军蓝 `#202C4B`、深蓝玻璃 `#245070`、墨色橡胶 `#171819`、黑色开口。它们让白模有“深端”，不会一整片发灰。
4. **一个信号色（≤10%）**：信号黄 `#E9DD3E` 的点/刻度/铭牌；橙红 `#FF5337`/`#FF6947` 只做 1–2 个小件（指示灯、反射点、线缆）；钢蓝 `#50798F` 可做整件玻璃/镜片主题。不要给整个模型上彩色。

### 3.4 接触阴影与遮蔽

- 静态外壳先体素化到 3D 纹理，再在 `MeshStandardMaterial` 的 `aomap_fragment` 注入采样代码。
- 采样三个距离（1.82 / 3.76 / 2.8+四向），把结果乘到 `indirectDiffuse`、`indirectSpecular`、`directDiffuse`、`directSpecular`。
- 这样即使转镜头，白模的接触暗部也不会闪；比实时 SSAO 更稳定、更便宜。

### 3.5 纸面/墨线后期

`createInkLayer` 是这套风格区别于普通 Three.js 场景的关键：

1. 把三维场景渲染到带深度纹理的离屏目标；
2. 用全屏着色器从颜色/深度中提取：
   - 深度二阶差与亮度梯度 → 硬边与细节线；
   - 邻近深度的接触/遮蔽 → 暗面；
   - 倾斜边缘两端的色温差 → 青/红（或黄/青）套印错位；
   - 屏幕空间行/列图案 → 网点与印刷条纹；
   - 剖切/扫描权重 → 墨线、描边、曝光强度。
3. 把墨线层叠到原画上，并与`paper`样式共用同一套印版对齐逻辑。

> 复用提示：如果团队无法维护复杂着色器，优先复用它的**静态成果**（在 Blender/Three.js 中按同样的灯棚与材质设置预渲染），再用 CSS/SVG 做套印错位、网点和标注；不要在网页里临时手写着色器来追这种效果，除非有专职图形工程师。

---

## 4. 交互与相机

- **旋转**：拖拽改变目标角，弹簧跟随；松手保留角速度，短时惯性后回稳。展品有自动缓慢旋转（减少动态时关闭，手动操作后停止）。
- **分解**：按组沿 `axis` 平移，`spread` 弹簧控制 0→1；同时计算包围盒并调整取景，避免零件移出画面。
- **聚焦**：点击标注/零件，把其他组淡化或点云化，只保留目标实体；相机中心与取景会跟随零件包围盒移动。
- **扫描**：`scan` 弹簧控制世界高度阈值，使实体自上而下变成点云；阈值边缘保留一条发光带。
- **分层**：总图的地形层与建筑层沿同一斜向偏移，蓝色几何体与黄色切面同时运动；滑块控制层间距。
- **相机**：建筑用正交/偏轴透视；展台用正交；缩放与平移用弹簧，并限制画面中心，不做无限自由相机。这样每件展品的最上镜角度可控。
- **减少动态**：所有弹簧 `snap()` 到终态；不启动自动旋转、视频式剖切或连续渲染；仍可交互，只是立即到位。

---

## 5. 工程结构（可复用的 Web 方案）

```
main thread
  └─ load dist/studio.js  (Three.js + engines)
       ├─ FieldStudio(view, onLost, onReady, onFrame)   // 五件展品
       ├─ FieldArchitecture(view, onLost, onFrame)      // 三站总图
       └─ FieldRecorder(view, onLost, onMessage)        // 纸带记录仪
  └─ worker (OffscreenCanvas)
       rendererFactory() -> createRenderer / createDiorama / createRecorder
```

要点：

- **同一份代码在 Worker 与主线程运行。** 通过 Blob URL 注入 `workerMain(api,key)`，避免单独的 worker 文件；失败时换一张 canvas 在主线程重放最新参数。
- **消息层只传数据与传输缓冲**：`samples` 的字段用 `ArrayBuffer` 转移；`init` 转移 `OffscreenCanvas`。
- **主线程只保存“最后一次参数”**：`resize/setState/show/activate`；其他有状态操作（dolly/rotate/separate/review 等）若需要回退，应自行重发（源站此处有改进空间，见审阅报告）。
- **只在需要时绘制**：展品由弹簧是否在动驱动；总图按需保持环境动画；页面隐藏、弹层打开、不可见时停帧。
- **降级链**：Worker WebGL → 主线程 WebGL → 静态预渲染图（带六面视图/线稿/切片）。任何一层失败都不让页面失去内容。
- **资源管理**：几何按 key 缓存；场景最多缓存 3 套；淘汰时释放材质、几何、3D 纹理、反射器；避免长驻页面的内存泄漏。

---

## 6. 可直接复用到网页的最小配方

### 配方 A：白模展台（Three.js，约 1–2 天）

```js
import * as THREE from 'three'
import {RoomEnvironment} from 'three/addons/environments/RoomEnvironment.js'

const renderer = new THREE.WebGLRenderer({canvas, antialias: true, alpha: true})
renderer.outputColorSpace = THREE.SRGBColorSpace
renderer.toneMapping = THREE.ACESFilmicToneMapping
renderer.toneMappingExposure = 0.95
renderer.shadowMap.enabled = true
renderer.shadowMap.type = THREE.PCFSoftShadowMap

const scene = new THREE.Scene()
const pmrem = new THREE.PMREMGenerator(renderer)
scene.environment = pmrem.fromScene(new RoomEnvironment(), 0.04).texture
scene.environmentIntensity = 0.72

const key = new THREE.DirectionalLight(0xfff7e9, 2.0)
key.position.set(-4, 7, 5)
key.castShadow = true
key.shadow.mapSize.set(1536, 1536)
key.shadow.bias = -0.0002
key.shadow.normalBias = 0.007
scene.add(key)
const fill = new THREE.DirectionalLight(0xd9e9ff, 0.8)
fill.position.set(4, 2, 2)
scene.add(fill)
scene.add(new THREE.HemisphereLight(0xeaf4ff, 0x929da8, 0.8))

const camera = new THREE.OrthographicCamera(-6, 6, 4, -4, 0.1, 100)
camera.position.set(2.5, 2.2, 6)

const mat = new THREE.MeshStandardMaterial({
  color: 0xf1efe8, roughness: 0.74, metalness: 0.04,
})
const accent = new THREE.MeshStandardMaterial({
  color: 0xffef00, roughness: 0.52, metalness: 0.1,
})
```

- 主体用正交相机；模型按装配组放入 `THREE.Group`。
- 不要加 HDR 网络请求；用 `RoomEnvironment` 或自备一张小型环境图。
- 拖拽用弹簧/惯性，不要每帧改材质；自动旋转在 `prefers-reduced-motion` 或用户交互后停止。
- 先显示一张 1600px WebP 静帧，WebGL ready 后再淡入 canvas。

### 配方 B：印刷感背景（无需 WebGL）

- 纸色底 + CSS 径向网点（`radial-gradient(circle at 1px 1px, rgba(23,24,25,.16) 1px, transparent 1.25px)`，18px 网格）。
- 从高度场或 SVG 生成一组等高线路径（1px、低透明度）；不要随机画“装饰曲线”。
- 大标题使用 `text-shadow: 2px 2px 0 #00b8c4, -2px -2px 0 #ff4b27` 之类模拟套印错位；只给大标题用，避免影响可读性。
- 角标用两条 1px 线交叉或四角 L 线；用 `currentColor` 与低透明度。
- 黄块套在标题后面时用 `box-decoration-break: clone`（`assets/yhmx-tokens.css` 的 `.yh-mark`）。

### 配方 C：剖面/爆炸图

- 在 PPT 或网页中用轴测平行四边形、厚度侧面、虚线轴线和细引线组成“层叠模型”；每层用纸白/黄/墨三色区分。
- 层与层之间保留 20–35% 的间隙；用一根虚线贯穿中心；标签 01/02/03 放在外侧，用细引线指向层。
- 交互版用 CSS transform 或 Web Animations 对层做 `translate`（`--yh-ease-settle`，约 520ms），并让按钮 `aria-pressed` 同步；减少动态时瞬移。

---

## 7. 为 PPT 准备 3D 画面

不要求 PPT 里跑三维，直接复用“白模 + 印刷”的静帧语言即可：

- **相机**：正交或轻微偏轴透视，避免广角畸变；主体占画面 55–70%，留出文字区。
- **灯光**：高调棚拍；暖主光在左上、冷补光在右；接触阴影清楚；背景纸白或深墨。
- **材质**：白/灰哑光 + 少量铝/黄铜高光；只给一个关键部件（轮毂、镜片、仪表刻度）上黄色/橙色/钢蓝。
- **输出**：PNG/WebP，1600–2400px 宽；最好输出透明底或纯色纸底，便于放在钢蓝/墨黑/全黄的整版画面上。PPT 中按硬边矩形裁切，四角可加对位十字或 1px 细框。
- **颜色**：白模图可以做“整版钢蓝 + 白模 + 黄绿点”或“墨黑 + 白模 + 橙红日轮”的组合，颜色来自场色和少量专色，而不是给模型本体上色。原工程的 3D 与平面共用同一套印样配色（见 `references/geometry-color.md`）。
- **构图**：物体可被标题压住一角；旁侧留出读数、编号和引线；不要用 PowerPoint 的 3D 旋转或立体图表。
- **一致性**：同一套 deck 的所有 3D 图共用同一光照方向、背景色和调色；不要混用写实渲染、卡通和线稿（除非是有意的三栏对照）。

---

## 8. 性能/降级清单

- [ ] WebGL 只在首屏内容可读后加载；`prefers-reduced-motion` 时禁用自动运动。
- [ ] 无 WebGL / Worker 不可用 / 上下文丢失时有静态图或线稿回退，并保证文案与操作仍可用。
- [ ] 视口不可见或页面隐藏时停止 rAF；弹层打开时暂停主画面。
- [ ] 限制像素比（源站约 `min(2, dpr, sqrt(2.7e6 / (w*h)))`），大画布降低分辨率。
- [ ] 对重复几何与材质做缓存；删除场景时 release 几何/材质/纹理；不要无限累积。
- [ ] 控制首屏体积：首屏不加载 Three.js；模型静帧与 3D 脚本分开；图表与线稿用 SVG/CSS 而不是 WebGL。
- [ ] 交互目标 ≥ 44px；键盘可旋转/缩放/分解；焦点可见；`aria-label` 描述三维视图。
- [ ] 用真实手机测试触控、横屏、低端 GPU；不要只在桌面 Chrome 上看效果。

---

## 9. 不应照搬的地方

- 不要复制 YHMX 的具体场景、建筑、车辆、证件或镜头设计来冒充自己的 3D 作品；学的是**光照、材质、信息层与动作逻辑**。
- 不必照搬它的整套 Worker/多引擎复杂度。小型作品集用一个主线程 Three.js 场景 + 静态回退就够；复杂度要匹配维护能力。
- 不要为了“高级感”堆砌着墨、颗粒、扫描线；源站的 VFX 都绑定具体交互（看地图、拆零件、印刷），没有交互理由的特效只会变噪音。

