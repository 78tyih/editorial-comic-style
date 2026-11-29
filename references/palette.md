# 配色规范 · Editorial Comic Style

以下色值从 B300 系列 100 张实图（社会学 10 + 术语库 20 + 扩展 50 + 各版本）用 PIL 像素采样 + 中位数统计反推得出，不是凭感觉设定。

## 当前有效核心色（v2 · 纯白背景）

| 角色 | 色值 | 采样口径 | 用途 |
|---|---|---|---|
| 背景 background | `#FFFFFF` | 用户最终决定 | 纯白，无米色、无纸纹、无暗角 |
| 墨线 black ink | `#2D2D2A` | 低亮度低饱和，中位数 | 勾线、轮廓 |
| 灰水洗 grey washes | `#9C9A93` | 中亮度低饱和，中位数 | 阴影、体积、景深 |
| 橙红点缀 accent | `#D88060` | 橙红高频色 | 每图一个视觉焦点区域 |

**米色 `#EFE7DB` 是历史版本**（早期 B300 图），已废弃，不得写进当前提示词。详见 `history/`。

**铁律：橙红集中在一个视觉焦点区域。** 允许对象内部少量断续笔触，不要碎片化散落。出现两个以上无关焦点就失去「点缀」意义，整图会变花。

## 橙红色的实际使用位置

在 80 张实图里，橙红被用在：

- 一个对话气泡（其余气泡灰）
- 一条路线 / 链条 / 管线（其余灰）
- 一个印章 / 箭头 / 高亮符号
- 服务器机身的一条细条纹
- 一个人影（其余人影灰）

## 机身色板（50 色，逐张不重复）

低饱和度是前提。写进提示词时用 `matte <color> chassis` 句式。

| # | 色名 | 英文 token | 主题组 |
|---|---|---|---|
| 1 | 深蓝 | deep navy | 人性 |
| 2 | 银灰 | silver grey | 人性 |
| 3 | 暗青 | dark teal | 人性 |
| 4 | 酒红 | burgundy | 人性 |
| 5 | 苔绿 | moss green | 人性 |
| 6 | 浅灰 | light grey | 人性 |
| 7 | 深棕 | deep brown | 人性 |
| 8 | 石板灰 | slate grey | 人性 |
| 9 | 蓝灰 | blue grey | 人性 |
| 10 | 深紫灰 | deep purple-grey | 人性 |
| 11 | 暖银 | warm silver | 资本 |
| 12 | 石墨 | graphite | 资本 |
| 13 | 暗铜 | dark copper | 资本 |
| 14 | 墨绿 | ink green | 资本 |
| 15 | 砂灰 | sand grey | 资本 |
| 16 | 海蓝 | sea blue | 资本 |
| 17 | 深灰蓝 | deep grey-blue | 资本 |
| 18 | 暗橙棕 | dark orange-brown | 资本 |
| 19 | 钢灰 | steel grey | 资本 |
| 20 | 紫铜 | purple copper | 资本 |
| 21 | 橄榄绿 | olive green | 权力 |
| 22 | 暖褐 | warm brown | 权力 |
| 23 | 冷灰 | cool grey | 权力 |
| 24 | 炭黑 | charcoal black | 权力 |
| 25 | 青铜 | bronze | 权力 |
| 26 | 灰绿 | grey green | 权力 |
| 27 | 赭石 | ochre | 权力 |
| 28 | 靛蓝 | indigo | 权力 |
| 29 | 银白 | silver white | 权力 |
| 30 | 铁灰 | iron grey | 权力 |
| 31 | 茶褐 | tea brown | 人脉 |
| 32 | 青灰 | cyan grey | 人脉 |
| 33 | 黄铜 | brass yellow | 人脉 |
| 34 | 深红 | deep red | 人脉 |
| 35 | 灰褐 | grey-brown | 人脉 |
| 36 | 墨黑 | ink black | 人脉 |
| 37 | 锡灰 | pewter grey | 人脉 |
| 38 | 奶油灰 | cream grey | 人脉 |
| 39 | 孔雀绿 | peacock green | 人脉 |
| 40 | 暗金 | dark gold | 人脉 |
| 41 | 铅灰 | lead grey | 地缘 |
| 42 | 豆绿 | bean green | 地缘 |
| 43 | 玫瑰灰 | rose grey | 地缘 |
| 44 | 松石绿 | turquoise green | 地缘 |
| 45 | 巧克力 | chocolate brown | 地缘 |
| 46 | 雾灰 | fog grey | 地缘 |
| 47 | 深橄榄 | deep olive | 地缘 |
| 48 | 珍珠灰 | pearl grey | 地缘 |
| 49 | 赤褐 | reddish brown | 地缘 |
| 50 | 暗钢蓝 | dark steel blue | 地缘 |

换主题时继续用这张色板，不要另起一套。超过 50 张时从表头重新循环，但要换视角和构图。

## 提示词里的色值写法

实测：直接写 hex 不如写色彩名 + 形容词稳定。推荐写法（v2）：

```text
pure white background (#FFFFFF), no beige or off-white tint, no paper texture,
black ink line art (#2D2D2A), grey washes (#9C9A93),
ONE muted orange-red accent (#D88060) as a single visual focus, low-saturation palette,
matte deep-red eight-GPU-card server rack
```

色值放在括号里作为辅助锚点，主力描述仍是色彩名。机身色板仍适用于 B 类人物服装色，逐张不重复。
