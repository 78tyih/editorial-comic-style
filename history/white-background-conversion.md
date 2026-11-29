# 纯白背景转换 · 后处理 SOP

当用户说「背景改成纯白 / 不要米色」但**主体要保留**时，不要重新生图——直接像素级换底色。主体一个像素都不动，比重新生成稳得多，也不消耗生图额度。

## 核心结论

米色纸底 `#EFE7DB`，与墨线 `#2D2D2A`、灰水洗 `#9C9A93`、橙红点缀 `#D88060` 区分明显。用「高亮度 + 低饱和 + 与边缘连通」的混合判据可以精准换掉背景。

## 算法要点

```python
v = rgb.max(axis=2)
sat = v - rgb.min(axis=2)
warmth = r - b
base = (v > 185) & (sat < 38) & (warmth < 45)
```

再用 `cv2.floodFill` 从四角灌入，只保留与边缘连通的米色区域。边界做 3×3 膨胀羽化，去掉米色描边。

**关键坑**：
1. 只写 `warmth > 3` 会漏掉中性米白背景（如 `EXT-24`、`GLO-01`）——必须用低饱和判据，不能只靠暖色。
2. 加边缘密度过滤（Canny）会误伤密集线稿图——不要用。留白型图用纯 flood fill 就够。
3. **场景型图例外**：机房、建筑、大面积地面/墙面这类图，米色是画面内容不是背景，洗白会毁图。识别出来后**保留原样**，不要强行处理。

## 验收

1. 生成 6×N 缩略图拼版（每张 240×135），一次看完所有图。
2. 检查：背景是否纯白；线稿和灰水洗是否完好；有没有被洗出白洞；场景图的米色是否保留。
3. 抽检异常图：bg_ratio < 0.3 或 > 0.95 的图优先看。

## Eagle 原地替换

Eagle 库路径：`<your Eagle library>/images/`
每张图一个 `<ID>.info/` 目录，内含原图 PNG + `_thumbnail.png` + `metadata.json`。

**必须做的三件事**：
1. 先备份整个 `<ID>.info/` 目录到工作区（覆盖不可逆）。
2. 覆盖原图 PNG，同时用 `cv2.resize` 重建 `_thumbnail.png`（长边 560）。
3. 清掉 `metadata.json` 里的 `palettes` 字段，让 Eagle 重算。主 `metadata.json` 里没有 items，不用动。

Eagle 的 item/list / item/info API **不返回物理路径**，只能按 ID 拼目录名。

## 相关工作区路径（本项目）

- 转换后图片：`<output dir>/`
- Eagle 备份：`<local backup>/`（163MB）
- ZIP：`deliverables/B300配图_纯白背景版_94张.zip`
- 处理脚本原型：`/tmp/batch_white.py`（需复制到 skill scripts/ 才能长期复用）
