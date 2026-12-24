# 空间感：十字骨架、象限与「要点从 x 落下」

> 这版按用户的手绘草图（以及 `test.pptx` 的象限关系）重做：**不是整页 3D 倾斜**，而是极简的 x / y 十字结构线 + 四象限排版；要点初始隐藏，切换到状态 2 时从 x 线向下擦出/落下。
> 资产：`assets/slide-space-demo.pptx`（2 页）、`assets/slide-space-demo-preview.png`（四态）、`assets/slide-space-demo.gif`（动画）；重建：`assets/tools/build_space_demo.py` → `finish_space_demo.ps1`。

## 1. 构图：先画十字，再放文字

- **x = 横结构线；y = 竖结构线**；交点 P 在画布**左下方**。状态 1 用 P1 = `(3.00, 4.65) in`，x/y 正交。
- **第一象限（Q1，x 上方 / y 右侧）**：大号「节标题」。**它的下缘与 x 相切**，不要悬空、不要压线。
- **第三象限（Q3，x 下方 / y 左侧）**：**主标题竖排**，延伸方向与 y 平行；字头朝向按你的阅读方向，demo 用旋转 270°（随状态 2 的 y 倾角变为 258°）。
- **第四象限（Q4，x 下方 / y 右侧）**：状态 2 的三个要点，沿 y 方向依次往下，落在 x 下方。
- **交点**放一枚很小的软黄圆点（`!!origin`），是唯一的信号色；其他全为纸白 + 墨 + 极少量钢蓝 mono 标签。
- 画面留白要大胆：状态 1 只有十字 + 两个标题；状态 2 才出现三条要点。**不要加板、卡片、底纹、照片**——空间来自轴线和运动。

> 参考 `test.pptx` 的**象限关系与斜交轴线**即可；它用了逐元素 3D camera，本 demo 改成更简洁的 2D 斜交：轴用细矩形旋转，文字用旋转，保持边缘清晰、可编辑，不需要 3D camera/GLB。

## 2. 两态参数（demo 已验证）

| 元素 | 状态 01 — 平 | 状态 02 — 斜交 | 说明 |
| --- | --- | --- | --- |
| x 线 | 过 P1 水平；长 24in，厚 0.035in | 过 P2，**−5°** | 长矩形中心在交点，旋转即绕交点转 |
| y 线 | 过 P1 垂直；长 20in，厚 0.035in | 过 P2，**−12°** | 与 x 不再垂直 → 象限有“空间/透视”张力 |
| 交点 P | `(3.00, 4.65)` | `(2.80, 2.45)` | 状态 2 上移，为 Q4 的要点让出空间 |
| 节标题 | 88pt，Q1，下缘切 x | 88pt，**−5°**（随 x），仍下缘切 x | 内容：`配送定价` |
| 主标题 | 28pt，竖排 270°，Q3 沿 y | 34pt，**258°**（270 −12，随 y） | 内容：`配送时限溯源` |
| 原点 | 0.23in 软黄圆，位于 P1 | 同，移到 P2 | `!!origin` |
| 要点 | **不存在（初始隐藏）** | 3 条，30pt，**−5°**（随 x），x 递增、y 递增 | `01 平台主导三组价格` / `02 计件收入与时间压力` / `03 规则由谁决定` |

坐标与角度都在 `build_space_demo.py` 顶部常量里，调起来很快。

## 3. 过渡：Morph + 三条逐条 Wipe（要点从 x 下拉）

1. **页间**：两页都是 **Morph**（by object，1.0s）。`!!x`、`!!y`、`!!section`、`!!main`、`!!origin` 在两页同名同类型 → Morph 补间轴线旋转、标题移动/旋转、原点位置。
2. **要点初始隐藏**：三条要点只存在于状态 2，状态 1 完全没有对象；Morph 只先动十字与标题，此时要点不出现。
3. **要点落下**：状态 2 上，三条要点 `bullet_1/2/3` **各自**加一条 `Wipe from top`（XML `filter="wipe(up)"`）——After Previous、每条 **0.42s**，顺序 01 → 02 → 03；每条文字的上边缘就在 x 下方，所以视觉上是真正被 x 向下“擦出/拉下”。
   - **不要合成 group 做一条 Wipe**：我们实测 PowerPoint 365 会把 group Wipe 渲成整组的**软淡入**（01 全字发灰、02 全字发灰……），看不清上边缘擦除，不像“下拉”。逐条 Wipe 才能看到字的上半截先出现、下半截被切掉。
   - 代价：这是 **3 个对象级动画**。它是 `SKILL.md` 规则 13 的唯一例外：占满全稿 3 个额度；审计用 `taste_audit.py --max-slide-animations 3`（总动画默认上限 3 仍通过）。整份 deck 只做 **1 次**这种三连 Wipe。
   - 方向必须是 **from top**：COM 设 `EffectParameters.Direction = msoAnimDirectionTop (10)`；导出的 XML 为 `filter="wipe(up)"`，逐帧确认第一条的**上半截**先出现。
   - 如果你想要更“掉下来”而不是擦出：可再叠 0.2s 下移/淡入，但会超过全稿 3 个动画额度且更花；**先用逐条 Wipe 方案**。
4. **总节奏**：Morph 1.0s → 短暂停 → 3×0.42s 要点依次落下 → 全静止。视频逐帧确认：Morph 期间没有要点，Wipe 开始后第一条上部先被擦出，然后 02、03 依次向下。页间不是 Cube/Flip，也不是逐块 fade。

### 复现命令

```sh
python assets/tools/build_space_demo.py          # 两页静态 + 每页 Morph（1.0s）
pwsh -File assets/tools/finish_space_demo.ps1    # 3× Wipe from top + 1.0s Morph
python assets/tools/morph_transition.py --apply --duration 1000 assets/slide-space-demo.pptx
python assets/tools/morph_transition.py --check assets/slide-space-demo.pptx
python assets/tools/morph_continuity.py --check assets/slide-space-demo.pptx \
    --anchors "!!x,!!y,!!section,!!main,!!origin"
python assets/tools/taste_audit.py --check assets/slide-space-demo.pptx --max-slide-animations 3
```

`finish_space_demo.ps1` 会把三条要点分别设为 After Previous、0.42s、Wipe from top；它在 `slide2.xml` 里应有 **3 个** `<p:animEffect filter="wipe(up)">`，时间线共 3 个动画。**最后一步 `--apply --duration 1000` 不能省**：PowerPoint COM 把 `Duration=1.0` 只存成 `spd="slow"`，不写 `p14:dur`；用本 skill 的 apply 再写一次显式 1000ms（幂等，不改动画）。`morph_continuity` 的锚点集合**不要**包含 `bullet_1..3`（它们只在状态 2 存在，是入场对象，不是跨页接力对象）。

## 4. 调试与限制

| 现象 | 调整 |
| --- | --- |
| 状态 1 标题没有“坐在 x 上” | 调 `section` 的 center y（demo 1.55in @ 状态2 / 3.93in @ 状态1），或把 x 的 y 微调 0.02–0.05in；字底与线要**相切**而不是穿过 |
| 状态 2 标题压住 y 线 | 把节标题往 Q1 右侧移（demo 已移到 center x=5.25in）；“部分标题”应完全在 y 右边 |
| 主标题不平行 y | 主标题 rotation = 270 + y 的角度（demo 270−12=258°）；同时确认它在 Q3（x 下、y 左） |
| 要点不像从 x 落下 | 确认每条都是独立 Wipe、**from top**、After Previous、0.42s；**不要 group 成一条 Wipe**（会变软淡入）；第一条要点上缘离 x 越近，落下感越强 |
| Morph 时要点提前出现 | 检查要点只在状态 2 存在；若还出现，确认它们没有被错误加进状态 1 或作为共享对象。必要时给状态 2 的 Wipe 加短延迟 |
| Wipe 一次性全出现 | 三条必须各自 After Previous（01→02→03），不要 `With Previous`；不要 group |
| 8 页里用几次 | **整份 deck 只放 1 次**这个三连 Wipe opener（3 个动画额度已用满）；视觉上如要第二个空间 opener，只做 Morph 斜交、不再加 Wipe。不要每页都做 |

**限制**

- Wipe 是对象级动画，不是页间转场；页间始终是 Morph。它只适合这种“要点入场”的一次性揭示；**3 条逐条 Wipe 已占满全稿 3 个额度**，其余页必须 0 个对象动画。
- 这是**2D 斜交坐标轴**，不是整页 3D 透视。若用户要求真实 3D camera，再做 3D 旋转，并重测文字清晰度；不要把 2D 斜交硬说成 3D。
- 在目标 PowerPoint 2019/365 放映确认；Web/Keynote/Google Slides 可能只显示静态状态。静态 PDF：状态 1 只有十字/标题；要另导一张状态 2（要点全显）作为主展示页，或 PDF 中把 Wipe 视为最终状态。
- 字体保持 Arial Black / Consolas / 微软雅黑；本 demo 主要用微软雅黑 + Consolas 小标签 + 软黄圆点。

## 5. 已验证记录（2026-12）

- 状态 1/2 静态渲染 1600×900：x/y 交点、节标题下缘相切、主标题沿 y、Q4 三条要点。
- PowerPoint 导出视频（4.65s）：约 1.8s 还是状态 1；2.7s Morph 中段已倾斜但**无要点**；3.3s Morph 结束仍无要点；3.5s 第一条的**上半截**先出现（硬边擦除）；3.65s 01 完整；4.2s 01+02 完整；4.6s 三条全显。
- 同一素材的 group Wipe 对照导出：逐帧只看到每条文字整体发灰（软淡入），看不到上边缘切分——因此改为**三条独立 Wipe**。
- `morph_transition.py --check`：2/2 Morph（1.0s）。
- `morph_continuity.py --check --anchors "!!x,!!y,!!section,!!main,!!origin"`：全部存在、类型一致。
- `taste_audit.py --check --max-slide-animations 3`：3 个 Wipe（全稿上限 3），无软黄+亮钢共信号，无长段落；仅提示“无大面积钢蓝/色场”（本 demo 是无场色极简页，正常）。
- **结论**：十字象限构图 + Morph 斜交 + 三条逐条 Wipe from top，可以达到草图所说的“要点从 x 下拉下来”的感觉，同时保持 Morph-first、可编辑、无 3D 文字重影。
