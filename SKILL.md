---
name: editorial-comic-style
description: 纯白背景灰调 editorial 漫画线稿配图 Skill。生成"纯白背景 + 墨线灰水洗 + 单一低饱和橙红点缀 + 图内零文字"的系列配图，支持八卡 GPU 服务器主体（B300 商业社会学/术语库）和人物关系隐喻主体（推特话题/关键词/商业观察），包含逐图规划、视觉验收与批量交付。触发词：漫画风配图、系列配图、灰调插画、editorial comic、批量出图、固定风格出图、套图、B300 配图、术语库配图、关键词配图。
agent_created: true
version: 2.0
---

# Editorial Comic Style · 灰调漫画系列配图

## Overview

一套从 B300 大宗贸易系列实图反推、经 112 张验收成果迭代出来的生图规范。核心是**风格与主体分离**：

- **风格锁死**：纯白背景、墨线灰水洗、单处橙红点缀、零文字、16:9 —— 每一张都一样。
- **主体放开**：视角、构图、场景规格逐张不同 —— 避免复制粘贴感。
- **主体分两类**：A 类服务器必须是可辨识八卡 GPU；B 类人物与关系承载概念，服务器/图表只作道具。

任何把主体也锁死的链路（如用一张锚点图派生整批）都会导致「所有图同一个角度同一个颜色」，必须避免。

## 规则优先级（冲突时从上到下）

1. 用户本次明确要求
2. 当前有效风格规范（本文件 + `references/prompt-template.md`）
3. 当前系列的主体 profile
4. 历史材料（`history/`）—— **只读，不得覆盖当前规则**

## 何时使用

- 用户要「按之前的风格」生成新主题配图、套图、词典图、系列图。
- 用户要批量出图，且要求视觉统一但主体不雷同。
- 用户提到 B300 / GPU 大宗贸易 / 商业社会学 / 术语黑话词典 / 推特话题 / 关键词配图。
- 用户只要一张图，但明确说「漫画风 / 线稿 / 灰调 / 无文字 / editorial」——同样适用。

## Workflow

### 步骤 0：确定主体模式与输入契约

先定 `subject_mode`：
- `gpu`：主体是可辨识八卡 GPU 服务器。读 `references/subject-gpu.md`。
- `human_metaphor`：主体是人物及其关系，服务器/图表只作道具。读 `references/subject-human-metaphor.md`。

模式由**本次创作意图**决定，不是看关键词里有没有「GPU」——「算力即权力」这类关键词也可以是人物隐喻。

输入是**已经确认的关键词清单**。没有清单时先写 `plan.md`，每张至少包含：

| 字段 | 说明 |
|---|---|
| 编号 | 稳定编号，重做也不变（如 `04`） |
| 关键词 | 交付文件名即关键词 |
| 来源 | 词频数值 / 笔记标题 / 用户原话 |
| 一句话 | 这张要表达什么 |
| 人物行为 | 谁在对什么做什么 |
| 人物关系 | 谁与谁发生什么关系 |
| 构图 | 从候选库取，但不要机械套用 |
| 橙红落点 | 一个视觉焦点，不是整片涂色 |
| 避免误读 | 这张最容易画错成什么 |
| 输出规格 | 尺寸 / 横竖比 / 安全边距 / 背景 |

需要从个人笔记挖关键词时，读 `references/keyword-sourcing.md`（可选前置流程，不是生图必经步骤）。**不要把笔记工具、凭证路径写进生图主流程。**

**规模**：新主题先出 2–3 张样张，确认「主体可读、纯白、橙红唯一、道具不抢戏」再扩批。超过 10 张分批生成，每批落盘后再开下一批。

### 步骤 1：固定风格 token

从 `references/prompt-template.md` 取「风格固定串」，原样拼进每一张图。不要凭记忆重写，不要逐张改写风格描述。

当前有效风格（终版决定）：

```text
pure white background (#FFFFFF), no beige or off-white tint, no paper texture,
black ink line art (#2D2D2A), grey washes (#9C9A93),
ONE muted orange-red accent (#D88060) as a single visual focus, no extra bright color blocks,
16:9 wide landscape composition.
```

**注意**：`paper` 已从风格串移除——它曾让模型生成米色纸纹和边缘暗角。灰水洗质感只用在主体内部。米色 `#EFE7DB` 是历史版本，不得出现在当前提示词或主色板里。

### 步骤 2：逐张写场景规格

不要只把主体名词换掉（「GPU server」→「trust」模型仍不知道画什么）。按步骤 0 的字段写完整场景规格。

写提示词时，**视角和主体色必须显式出现在同一句里**，例如：
`matte deep-red eight-GPU-card server rack, THREE-QUARTER VIEW`。

候选视角/构图/隐喻见 `references/body-parameters.md`，但**不要机械遍历全部姿态**——为变化而变化会牺牲语义。

### 步骤 3：生成与下载

优先 Miora：`mcp__miora__miora_text_to_image`。本套风格是纯文字生成，**不用 edit_image 锚点派生**。先调 `connect_cloud_service` 取凭证；凭证不写文件、不出现在回复里。

`signedUrl` 本地下载失败时替换域名：`cos-internal.ap-guangzhou.tencentcos.cn` → `cos.ap-guangzhou.myqcloud.com`。凭证失效报 `AUTH_INVALID_TEMP_KEY` → 重新取凭证重试。

批量下载用 `scripts/batch_download.py`，喂「文件名 → signedUrl」JSON。

### 步骤 4：验收（分诊 → 视觉复核 → 局部重做）

1. **自动检查**：`scripts/ocr_check.py` 扫文字；核对尺寸、数量、重名、文件名与清单一致。
2. **OCR 只是分诊**：命中不等于有文字，线稿纹理常被识别成乱码；OCR 未命中也不代表合格。
3. **逐张视觉复核**：人类可读的字母/数字/签名才算文字问题。同时看：
   - 去掉文件名后相邻图是否仍明显不同
   - 是否「概念换了画面没换」（信任/资金/圈层全画成桥）
   - 是否「符号代替表达」（女性主义只有女性头像、好奇心只有问号）
   - 构图是否意外表达支配/依附/交易关系
   - 道具是否抢走人物主体
   - 纯白是否让人物漂浮（允许局部投影/地面线）
   - 橙红是否碎成信息噪声
4. **局部重做**：只重做有问题的那几张；若整批背景或风格偏移，修共同提示词后重做受影响项。重做后与邻近图一起复核一致性（人物比例、灰度深浅、橙红面积、线条粗细）。
5. **更新清单**：重做后检查 ZIP、缩略图、Eagle 都指向最新版。

### 步骤 5：交付

1. 建 `.miora` 画布写全部成品并打开。
2. `scripts/eagle_import.py` 导入 Eagle 目标文件夹（参数名是 `folderName`；`item/list` 的 `folderId` 过滤不可靠，用 `folders[]` 核对）。文件名即关键词，Eagle 标题同关键词。
3. `scripts/zip_utf8.py` 打 ZIP（**不要用系统 `zip`**——当前环境实测中文文件名会乱码），自动校验归档文件名与清单一致。
4. `scripts/make_contact_sheet.py` 生成总览图，用于整批视觉复核。
5. 交付时 `present_files` 首位放画布，后面跟全部 `copied_assets`；再 `miora_open_canvas`。

## 关键约束

- **图内零文字**：强约束段原样保留，文件、屏幕、印章、硬币、地图一律空白。
- **A 类八卡可辨识**：不能退化成通用机箱或抽象水塔；仅靠提示词不能证明数量正确，必要时给参考图。
- **B 类人物承载概念**：人物动作和关系必须能一句话说清，服务器/图表退为道具。
- **橙红单焦点**：一个主要视觉焦点区域，允许对象内部少量断续笔触，不要求严格一个连通色块。
- **当前默认不加亮色块**：用户未来明确要求探索时另开实验版本，不覆盖默认规范。
- **成套但不雷同**：风格锁死，主体放开。用户已明确反感同角度同颜色。
- **先小样后扩批**：新主题先 2–3 张门禁，避免整批返工。

## Resources

### 当前有效
- `references/prompt-template.md` — 风格固定串、no-text 强约束段、提示词组装模板（含版本号）
- `references/subject-gpu.md` — A 类八卡服务器主体配置
- `references/subject-human-metaphor.md` — B 类人物隐喻主体配置与构图候选库
- `references/body-parameters.md` — 视角库、构图库、主题→隐喻映射、反雷同检查
- `references/palette.md` — 精确色值、50 色低饱和色板
- `references/keyword-sourcing.md` — 可选选题前置：关键词输入契约与来源标注
- `references/delivery-pipeline.md` — Miora 下载、OCR、Eagle、画布、ZIP、坑
- `scripts/batch_download.py` — 批量下载 signedUrl
- `scripts/ocr_check.py` — tesseract 批量文字分诊
- `scripts/eagle_import.py` — 批量导入 Eagle
- `scripts/zip_utf8.py` — UTF-8 ZIP 打包 + 归档名校验
- `scripts/make_contact_sheet.py` — 缩略图总览

### 历史（只读，不用于当前生成）
- `history/color-theory-monochrome.md` — 亮色块试错全记录，最终决定：不加
- `history/soft-bright-accent.md` — 低饱和高明度色板（已废弃）
- `history/white-background-conversion.md` — 早期米色图转白底 SOP（现默认直接生成白底）
- `history/monochrome_accent.py` — 亮色块后处理脚本（已废弃，移出可执行路径）
- `history/white_background.py` — 批量换底色脚本（已废弃）
