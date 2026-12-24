# 空间感：平面 → 透视的 Morph（已验证）

> 目标：像草图那样，一页平铺的版面（顶栏 + 左侧竖题 + 主内容）在翻页时**整张纸进入 3D 透视**，读完再进入正文——有空间感，但仍然是 PowerPoint 的 **Morph**，不是 Cube / Flip 页间转场。
> 对应资产：`assets/slide-space-demo.pptx`（2 页）、`assets/slide-space-demo-preview.png`、`assets/slide-space-demo.gif`；重建脚本：`assets/tools/build_space_demo.py` + `finish_space_demo.ps1`。

## 1. 原理（一句话）

把整块版面（所有形状、文字、线、数字）组合成一个**原生 group**，给这个 group 设置 **3D Rotation（scene3d camera）**：

- 第 1 页：同一 group，camera 在 0°（平视）；
- 第 2 页：同一 group，camera 带透视 + 倾斜角度；
- 两页都设为 **Morph**。

PowerPoint 会补间这个 group 的 `scene3d` 相机参数，所以整张纸作为**同一个平面**从平铺倾成透视。文字、线条、编号都跟着走，不是整页截图翻转，也不是把图变 3D 模型。

> 已在 PowerPoint 16（Microsoft 365）用导出的 MP4 逐帧确认：平铺 → 中间态 → 透视态连续；中间帧确实在渐渐倾斜，不是淡入。截图见 `slide-space-demo-preview.png`（平铺 / 中间 / 透视三态）。
> **注意：** 普通 `Morph` 检查看不出这一点；要检查 `scene3d` 是否在 group 上、两页是否都设置了相机。`morph_transition.py --check` 只能确认页间是 Morph。

## 2. 这套 demo 的参数（可直接用）

- 画幅 16:9；纸面 group `!!plane` 在 13.33×7.5 slide 里的平铺位置约 `x=.92, y=.78, w=11.5, h=6.1 in`，背景是深墨 + 细点；**背景、顶部 demo 标签在 group 外**，保持平面；纸面在组内。
- 两页的 `!!plane` 都要有相机：
  - `Perspective = msoTrue`（PowerPoint 里为“透视”）
  - `FieldOfView = 45`（demo 用 45°；40–50° 合理）
  - 第 1 页 `RotationX/Y/Z = 0/0/0`
  - 第 2 页 `RotationX=-21, RotationY=18, RotationZ=-6`
- 第 2 页整组再 **缩到 0.90**、轻微左上移（`-0.10, -0.12 in`），给透视后的大边留出安全边；视觉上也是“退后一点”，空间感更强。
- 两页 `EntryEffect=3954`（Morph by object），`Duration=1.2s`，不是默认的 0.7s 左右就闪完。
- 所有 `plane_*` 对象在 finish 里自动合为一组，组名 `!!plane`；**不要**把背景、页眉、摄像头标签合进去。

### 复现（PowerPoint COM / PowerShell）

```powershell
# 对每页：把 plane_* 形状整组
$grp = $slide.Shapes.Range([int[]]$planeIndices).Group()
$grp.Name = '!!plane'

# 两页都要设相机（否则第 2 页可能只淡入，不补间 3D）
$grp.ThreeD.Perspective = -1   # msoTrue
$grp.ThreeD.FieldOfView = 45

# 第 1 页（平）
$grp.ThreeD.RotationX = 0; $grp.ThreeD.RotationY = 0; $grp.ThreeD.RotationZ = 0

# 第 2 页（透视；整组稍微后退）
$grp.ThreeD.RotationX = -21; $grp.ThreeD.RotationY = 18; $grp.ThreeD.RotationZ = -6
# 再对第 2 页 group 宽高 *0.90，并保持中心 / 略微左上移
```

完整脚本见 `assets/tools/finish_space_demo.ps1`；它也会保存并`--check`；demo 的完整构建命令：

```sh
python assets/tools/build_space_demo.py
pwsh -File assets/tools/finish_space_demo.ps1
python assets/tools/morph_transition.py --check assets/slide-space-demo.pptx
```

## 3. 在真实 deck 里怎么用（重要）

### 页面类型：**section opener / 换场页**，不是正文页

1. 设计一张**平铺的章节页**（顶栏大节标题、左侧竖排小节题、3 条以内的主干内容；照草图布局即可）。
2. 把整页纸面（背景纸板 + 顶栏 + 左侧竖题 + 行 + 编号）编成**一个 group** `!!plane`；只把**环境背景、摄像头小标签**留在组外。
3. 复制这页到下一页，保持 `!!plane` 同名同结构；只改第 2 页 group 的 3D Rotation（以及整组缩放/位置）。
4. 两页都设为 Morph（1.0–1.4s）；页间不加 fade/wipe、不用 Cube/Flip。
5. 后面接正文时，至少保留一个**同名锚点**（如 `!!field` 深色底 / 页眉）和相同的版式语法；或者把透视页当本章收束页。

### 限制 / 取舍

- **一整套 deck 用 1–2 次**（每 8 页最多 1 个这种 moment）。它是“场”的强调，不是每页都翻的滤镜；用多了会审美疲劳，也会影响正文可读性。
- **透视页字要大、正文要少。** 透视会压缩远端；小字、右端细节、脚注会在倾斜后太小/发虚。demo 的右端详情已删除，只留标题、三行主项与短句。别把整段正文放进透视页。
- **文字在动画中可能有轻微重影/发软**（原生 3D 文字补间），最终静止帧应清晰（demo 的静态导出清晰）。重要信息不要只在中间帧出现；PDF 静态帧要成立。
- **组内不要放视频、3D 模型、图表或 SmartArt 去做 3D 旋转。** 把这些对象排除在 group 外，或只用原生形状/文本。
- **平面不是实体。** 只有一张纸的透视，没有厚度、折痕、翻页轴；要做折叠/翻页需要把顶栏/左栏再拆成单独 group 分别设 3D 旋转（这属于进阶玩法，先验证再交付）。
- **兼容性**：PowerPoint 2019/365 的 Morph 才可能补间 3D 旋转；旧版、WPS、Keynote、Google Slides 可能只显示静帧或淡切。必须提供静态 PDF；3D 旋转的最终静止状态本身也要可读。
- **旧版 / Web 回退**：本 demo 的 PowerPoint 视频导出确认了过渡；在目标版本里逐页放映确认。不要把“在 PowerPoint 2019 里可能不支持”说成保证。
- **对象名**：如果保留 skill 默认的 `!!field` / `!!title` 四锚点，`!!plane` 是额外主锚点；`morph_continuity.py` 可以只传自定义集合，例如：
  ```sh
  python assets/tools/morph_continuity.py --check deck.pptx --anchors "!!field,!!plane"
  ```
  （本 demo 只有 `!!plane` 一个连续锚点；做正式 deck 时按你的故事板选锚点集合。）

## 4. 参数调试手册

| 现象 | 调整 |
| --- | --- |
| 像普通平面歪了一点，没有透视 | 确认 `Perspective = -1`（msoTrue）、`FieldOfView` 40–50；只用 RotationX/Y/Z 不一定有透视 |
| 只有 fade，没有 3D 补间 | 确认 **两页的 group 都有 scene3d 相机**；还是不行就确认 PowerPoint 版本支持 Morph + 3D；用目标版本测试 |
| 右/下边被切到 slide 外 | 减小 `RotationY`/`RotationX`；整组 scale 0.88–0.94 并轻微左上移；别靠负边距硬裁 |
| 倾斜后右端文字看不清 | 删掉右端小字；把关键句移到左/中；字号提高；只留 3 条主项 |
| 中间帧文字重影太明显 | 缩短过渡到 1.0s 或减少角度；重要文字保持静态/大字号；或用预渲染静帧替换本轮透视页（仅当用户接受） |
| 动画太慢/太急 | duration 1.0–1.4s；角度越大需要越慢；别低于 0.9s |
| 想反向（透视 → 平） | 交换两页的相机状态即可；同样两页都设 Morph |

---

## 5. 和已有规则的关系

- **仍然是 Morph-first**：页间只允许 Morph；不是 Cube / Flip / Rotate 转场。页内也不靠逐块 fade/wipe。
- **锚点角色**：`!!plane` 是额外的主接力；背景、页眉等安静锚点留在平面或组外。故事板里写清“整个平面 → 整组 3D 旋转 X/Y/Z + 后退”，不是只写“加空间感”。
- **可读性与预算**：透视页本身是**一场视觉事件**，上屏只留节标题、竖题、3 条主项和一句落点；正文解释进备注。
- **语体**：它是 section transition，不是每页都做“电影运镜”；克制使用。
- **兼容性**：所有非 PowerPoint 目标都要提前说明并给静态回退。

---

## 6. 已验证记录（2026-12）

- 用 `build_space_demo.py` 生成 2 页平铺纸面；`finish_space_demo.ps1` 把 `plane_*` 合成 `!!plane`，设置相机与 3D rotation；两页 Morph 1.2s。
- PowerPoint COM 打开：`slide 1` / `slide 2` 均 `EntryEffect=3954`；`slide 2` 的 group 为 `Perspective=-1, FieldOfView=45, RotationX=-21, RotationY=18, RotationZ=-6`。
- PowerPoint 导出视频（H.264，1280×720 等效）逐帧抽查：平铺保持到约 2.4s，2.8s 开始倾斜，3.4–4.2s 透视逐步到位；不是淡切。
- **结论**：Morph + group 3D Rotation = 可行的“纸面进入 3D 空间”技术路径。若你只在 PowerPoint 2019/365 使用，推荐把它做成 section opener；Web/PDF 只交静态两张。
