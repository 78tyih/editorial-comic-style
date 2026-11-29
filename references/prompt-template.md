# 提示词模板 · Editorial Comic Style

## 风格固定串 v2（每张图原样复用，不要改写）

```text
Editorial comic illustration, clean black ink line art with selective grey washes,
pure white background (#FFFFFF), no beige or off-white tint, no paper texture,
flat 2D, low-saturation palette, ONE muted orange-red accent (#D88060) as a single visual focus,
no extra bright color blocks, 16:9 wide landscape composition.
```

**v2 变更**：移除 `off-white paper`（曾导致米色纸纹和边缘暗角），改为显式纯白 + 排除纸纹。橙红从「唯一颜色」放宽为「单一视觉焦点区域」，允许对象内部少量断续笔触。米色与亮色块历史见 `history/`，不得写进当前提示词。

## 主体参数槽（每张图替换）

```text
Main subject: a clearly recognizable eight-GPU-card server rack,
matte <BODY_COLOR> chassis with visible GPU card array, cooling fans and heatsinks,
thin orange-red accent stripe. <VIEWPOINT>.

Scene metaphor: <SCENE_DESCRIPTION>. Concept: <CONCEPT_LABEL>.
Keep graphic, symbolic, readable, well-spaced.
```

## 风格描述串（原样复用）

```text
Style: minimalist editorial manga / economic essay illustration,
confident ink outlines, subtle grey wash shadows, restrained detail density, no photorealism.
```

## no-text 强约束段（原样复用，不可删减）

```text
CRITICAL: absolutely NO TEXT anywhere in the image.
No letters, no words, no labels, no numbers, no signatures, no readable characters of any kind.
All documents, screens, seals and coins must be completely blank.
```

按主题可追加细化，例如地图图加 `Map grid must have no place names or markings.`，芯片图加 `Circuit patterns must be purely abstract, not readable.`。

## 完整范例（第 31 张 信息节点 · v2 纯白版）

```text
Editorial comic illustration, clean black ink line art with selective grey washes,
pure white background (#FFFFFF), no beige or off-white tint, no paper texture,
flat 2D, low-saturation palette, ONE muted orange-red accent (#D88060) as a single visual focus,
no extra bright color blocks, 16:9 wide landscape composition.

Main subject: a clearly recognizable eight-GPU-card server rack, matte tea-brown chassis
with visible GPU card array, cooling fans and heatsinks, thin orange-red accent stripe.
TOP-DOWN BIRD'S-EYE VIEW.

Scene metaphor: the server sits at the center of a dense network of intersecting lines;
a single small human figure stands at the convergence point, many threads radiating outward
and crossing. Concept: information node, one person at the center of many channels.
Add a few tiny abstract silhouettes at line endpoints. Keep composition graphic, symbolic,
readable, well-spaced.

Style: minimalist editorial manga / economic essay illustration, confident ink outlines,
subtle grey wash shadows, restrained detail density, no photorealism.

CRITICAL: absolutely NO TEXT anywhere in the image.
No letters, no words, no labels, no numbers, no signatures, no readable characters of any kind.
All documents and screens must be completely blank.
```

## 生成参数

- size: `1536x864`
- 工具：`mcp__miora__miora_text_to_image`
- 前置：调用 `connect_cloud_service` 取凭证

## 已验证的失败模式

1. **用锚点图派生整批** → 所有图同一角度同一颜色。不要这么做。
2. **只写「漫画风」不写线稿/灰水洗/单一点缀** → 出图风格漂移。
3. **no-text 只写 "no text"** → 仍会出英文单词。必须用完整强约束段。
4. **主体只写 "server"** → 退化成通用机箱。必须写 `eight-GPU-card server rack` + `visible GPU card array, cooling fans and heatsinks`。
