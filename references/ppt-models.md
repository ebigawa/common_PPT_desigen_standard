# PPT 里的 3D 模型：原生 GLB 能做到什么

**可以，而且比“把渲染图贴进去”更有用：** 现代桌面 PowerPoint 支持把真实 3D 模型直接嵌入幻灯片，在编辑模式拖动旋转，在放映时用 **Morph** 或 **3D 动画** 改变视角，也可以和其他 PPT 形状、文字、图表混排。但它不是 WebGL、Blender 或 CAD：没有实时着色器、粒子、物理、剖切测量，也不保证放映时的自由拖拽。**PPT 全篇仍须逐页设置平滑（Morph）切换**；3D 只是可以作为接力主角的一种原生对象。

> 演示文件：`assets/slide-3d-model-demo.pptx`（第 1、2 页为同一 GLB 的两个视角，全 3 页均已设置 Morph；第 3 页为流程与限制）。
> 原始模型：`assets/field-terminal.glb`（2.4 MB，本 skill 原创）。
> 回退静帧：`assets/endfield-model.png`、`assets/loading-scene-a.png`（加载屏合成场景）。
> 配套参考：`references/endfield-study.md`（视觉方向）、`references/ppt-animation.md`（Morph / 视频 / 综合策略）。

---

## 1. 三种“在 PPT 里放模型”的路线

| 路线 | 你得到什么 | 优点 | 代价 | 最适合 |
| --- | --- | --- | --- | --- |
| **A. 原生 3D 模型**（GLB 等） | 可拖拽旋转、可换视图、可用 Morph / 3D 动画的物体 | 文件小、可编辑、交互感强；与 PPT 原生形状/版式融合 | 材质光照控制有限；版本/平台兼容性有限；复杂动画弱 | 产品单个物体、设备/零件展示、白模、视角变化 |
| **B. 预渲染 PNG / 序列 / MP4** | 每帧都可精确控制材质、灯光、粒子、拆解 | 视觉上限最高；任何能放图片/视频的 PPT 都能用 | 不可旋转；视频体积大；交互弱 | 白模拆解、粒子、爆炸图、复杂运动、兼容性优先 |
| **C. 网页 / 视频伴页** | 实时 WebGL 交互、参数、相机、材质 | 真正的交互与实时渲染 | 需要浏览器；不是“纯 PPT” | 需要观众自己旋转/点选产品的场景 |

**一句话**：一个物体、几个视角，用 **A**；复杂光影和运动，用 **B**；真交互，用 **C**。不要把三者混成一句“PPT 支持 3D 吗”来回答。

---

## 2. 原生 3D 的支持范围（PowerPoint 桌面版）

### 2.1 支持的文件格式

PowerPoint 桌面版可通过 **插入 → 3D 模型 → 此设备** 导入：

- **GLB**（二进制 glTF，推荐；内嵌贴图、体积相对可控）
- FBX、OBJ、PLY、STL、3MF

> 以目标机器上的 PowerPoint 版本为准；GLTF（非 binary）与其它格式/压缩扩展未必支持。导出前最好只保留一个简化模型、一个材质集合、内嵌贴图。微软的格式列表见文末参考。

### 2.2 能做

- **编辑模式自由旋转**：选中模型，拖动中心的 3D 控件，可 360° 旋转/俯仰；也有旋转手柄和缩放。
- **3D 模型视图**：`3D 模型` 选项卡里的预设视角；`Pan & Zoom` 控制物体在画面内的取景。
- **相机/场景光照**：可选择不同的 3D 场景光照预设、方向；不是 Blender 式自由布光。
- **动画**：较新的桌面版 / Microsoft 365 的 `3D 模型` 选项卡可添加/播放 **Turntable / Swing / Jump & Turn / Arrive** 等视角动画；本机 PowerPoint 16 的 COM 类型库也包含这些 3D 动画枚举，但具体菜单与可用性以目标版本为准。
- **Morph 过渡**：同一模型在两个同名对象、不同视角/旋转状态之间，可用 Morph 形成连续转动；微软官方说明也把“用 Morph 让 3D 模型旋转”列为用法。
- **与 PPT 叠加**：模型是一个形状，可被 2D 标注、细线、文字、色块覆盖；也可被置于图文版式中。

### 2.3 不能做 / 不要假设

- **不是实时渲染引擎**：不能跑自定义着色器、粒子、屏幕后期、扫描/点云、流体、物理；这些用预渲染或视频/网页。
- **放映时的自由拖拽不保证可用**：编辑模式拖动是明确的；放映模式里有些版本/环境只能播放动画，不能像网页那样随手转。演示里应把 **每页 Morph + 同名 3D 模型**（或同页 3D 动画）当主方案，不要依赖“观众自己转”。
- **没有 CAD 语义**：不能剖切、测量、驱动参数、读尺寸标注；它只是外观模型。
- **平台限制**：PowerPoint for the web、PDF、部分旧版、某些非 Windows 环境可能只显示静帧、占位或直接丢失 3D；始终提供 PNG 回退。
- **体积与性能**：模型/贴图越重，打开、翻页和放映越慢；复杂模型建议预渲染或压缩。不要把几十 MB 的模型散落在很多页。
- **不是“导入整个 Unity/Blender 场景”**：只保留可渲染的网格与材质；骨骼、动画片段、Morph Target、脚本、场景节点不会自动变成 PPT 动画。
- **跨软件**：Google Slides / Keynote 打开通常不会保留原生 3D 交互；需要导出 PDF/图片或视频作为分发版。

---

## 3. 推荐工作流（从模型到幻灯片）

1. **在建模工具里定好“一个上镜角度”**
   - Blender / Three.js / 其他 DCC → 清理：删除隐藏面、合并材质、应用变换（Apply Transform）、居中、Y 轴向上、合理尺度。
   - 贴图：优先内嵌；控制到 1K–2K；尽量用 baseColor / roughness / metallic，复杂节点烘焙后再导出。
   - 导出：**GLB**；文件建议控制在几 MB 到十几 MB；三角面数控制在能流畅编辑的范围内。
   - 本 skill 的原创模型是 2.4 MB、白+黄+铜+深蓝材质，正好适合“单个物体 + 几个视角”。
2. **插入 PPT**
   - 插入 → 3D 模型 → 此设备 → 选择 GLB。
   - 用 `3D 模型` 选项卡试几个视角和 Pan & Zoom，确保主体不被裁切。
   - 如需多个角度：复制幻灯片、保留对象名称（选择窗格），只改模型旋转/视角。
3. **选择动画方式**
   - **Morph**：两页里模型同名 `!!model`、只改旋转；**每一页（含首尾）都设“切换 → 平滑（Morph）”**，byObject、约 0.7s。本 skill 的 demo 全 3 页都采用平滑切换。
   - **Turntable / Swing / Jump & Turn**：在 `3D 模型` 选项卡里直接添加；适合单独的展示页。
   - **复杂运动**：回到 Blender / Three.js 预渲染成 MP4，或拆成多张 Morph 状态；不要试图在 PPT 里做粒子/剖切。
4. **做回退**
   - 把最佳角度导出为 PNG，放在同一页的底层或单独的备用页；PDF/网页分享时用静态版本。
   - 在讲者备注里写明“需要 PowerPoint 桌面版播放 3D”。
5. **实测**
   - 必须用目标演示机器（投影电脑/服务器）打开并放映，检查：模型能否加载、旋转、动画是否流畅、是否有字体/平台差异。只在本机编辑模式成功不算交付验证。

### 命令行/脚本补充（Windows）

- PowerPoint COM 可插入模型：`Shapes.Add3DModel(FileName, LinkToFile, SaveWithDocument, Left, Top, Width, Height)`；返回的形状可读取 `.Model3D.RotationX / RotationY / RotationZ`。
- 本 skill 的 `assets/tools/finish_3d_demo.ps1` 就是这条路径：插入原创 GLB → 两页同名 `!!model` → 第二页旋转 → 对**所有页**循环设 `EntryEffect = 3954`（Morph by object）；保存后运行 `morph_transition.py --check`。
- 注意：本机（PowerPoint 16.0 build 20625）用 COM 给 3D 模型调用 `TimeLine.MainSequence.AddEffect(..., 152, ...)`（Turntable）会返回 “Invalid request”；3D 动画请优先在 PowerPoint 界面添加。Morph、3D 模型插入与旋转已验证可用。
- 从来源复现：`python assets/tools/build_endfield_3d_demo.py` 生成基础版式，然后用桌面 PowerPoint 运行 `assets/tools/finish_3d_demo.ps1`。基础文件在 `assets/tools/slide-3d-model-demo-base.pptx`（生成后），最终文件为 `assets/slide-3d-model-demo.pptx`。

---

## 4. 用于 PPT 的视觉建议

- **一个模型，一个主角**：一页只展示一个物体；同一页不要塞三个无关模型。给模型足够留白和统一的暗色/亮色背景。
- **模型 + HUD 标注**：用细线、编号、短标签指向部位；模型上放少量黄点，其余信息在右侧/下侧文字区。避免把文字贴在模型高光/复杂纹理上。
- **材质做减法**：白/象牙/灰 + 一种金属（黄铜/钢）+ 一个信号色（黄）；与 `references/design-language.md`、`references/three-d.md` 中“白模 + 单点专色”的方法同源。Endfield 方向可以把底色换成深色，让模型更亮。
- **光从哪来**：统一暖主光 + 冷轮廓光；白模不要纯白，用浅灰/象牙色，阴影接触处要暗。PPT 自带光照有限，重要画面先预渲染一张主视觉。
- **不要用 PPT 的“3D 旋转”形状效果冒充 3D 模型**：PowerPoint 形状的 3D 旋转/棱台是 2.5D 效果，和真正的 3D 模型是两回事；没有可旋转的网格与材质。
- **模型不是装饰**：如果只是一个质感背景，用静帧即可；需要视角变化/可编辑时再上原生 3D。

---

## 5. 适用场景清单

| 场景 | 推荐 |
| --- | --- |
| 产品/道具 360° 展示 | 原生 3D + Turntable / Morph 两视角 |
| 白模建筑/设备拆解 | 预渲染多状态；或 3D 模型 + 两页 Morph；复杂拆解用视频 |
| 材质/灯光研究 | 预渲染（Blender/Three.js），不要在 PPT 里追求复杂材质 |
| 需要观众自己转、点选部件 | 网页（Three.js）或视频 + 二维码；PPT 内做可点击热区/触发器只能做简化互动 |
| 跨平台、PDF 分发 | 静帧 PNG / MP4；3D 作为可选增强 |
| 汇报里快速展示一个物体 | 原生 GLB + 一个好看的编辑视角 + 静帧回退 |

---

## 6. 本 skill 的 demo 细节

- `slide-3d-model-demo.pptx`：3 页（封面物体、第二视角、流程与限制）；全 3 页均已设置 Morph；模型名为 `!!model`，前两页同名。
- 模型由原创几何构成：白色/象牙台阶底座、深蓝采样环、黄铜内环、黄色信号条、小碟与天线，由 Three.js 导出 GLB；不是任何游戏模型。
- 演示的编辑验证：PowerPoint 16.0（build 20625）中 `Add3DModel` 成功；`Model3D.RotationY` 可读写；第 2 页 `EntryEffect=3954`。整份资产已用 `morph_transition.py --check` 确认全 3 页为 Morph；放映中的实际补间/3D 动画请在目标机器按 F5 确认。
- 回退：`assets/endfield-model.png`（透明底静帧）和 `assets/loading-scene-a.png`（合成场景）可直接用于兼容版本。

---

## 7. 参考

- Microsoft Learn：[Shapes.Add3DModel method (PowerPoint)](https://learn.microsoft.com/en-us/office/vba/api/powerpoint.shapes.add3dmodel)
- Microsoft Support：[Get creative with 3D models](https://support.microsoft.com/en-us/office/graphics-visuals/get-creative-with-3d-models)
- Microsoft Q&A：[3D model in PowerPoint — supported formats](https://learn.microsoft.com/en-us/answers/questions/5032024/3d-model-in-powerpoint)
- `references/ppt-animation.md`：Morph / 淡入 / 视频 / 触发器的 PPT 动效对照。
- `references/endfield-study.md`：Endfield 方向的深色 HUD、图标与加载/切换研究。
