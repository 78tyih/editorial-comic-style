# editorial-comic-style

**一套画了 112 张图才稳定下来的配图方法：风格锁死，主体放开。**
A reusable **image-generation skill** distilled from 112 verified outputs — pure-white background, black ink line art, grey washes, one muted orange-red accent, zero text.

![16 张真实产出样本](preview-grid.webp)

**看效果** → [预览页 preview.html](preview.html) · [介绍推文](sample-tweet.md)

预览页把 16 张样本一张一张摊开，每张都配一句人话解释：先看 GPU 服务器，再看人与关系，最后看从笔记里挖出来的商业关键词。

同一套视觉语言既能画八卡 GPU 服务器，也能画信任、好奇心、圈层链接这类没有实体的人文学概念。换主题不用从零描述风格。

**Live deliverables**: those 112 images live in the local WorkBuddy workspace and Eagle library; this repo holds the method and 16 showcase samples, not the archive.

## Contents

```
editorial-comic-style/
├── SKILL.md                          # entry: rules, priority, workflow, verification
├── references/
│   ├── prompt-template.md            # style token v2 + no-text constraint + prompt assembly
│   ├── subject-gpu.md                # profile A: eight-GPU server subject
│   ├── subject-human-metaphor.md     # profile B: people & relationships as subject
│   ├── body-parameters.md            # view / composition / metaphor candidate library
│   ├── palette.md                    # exact values + 50 low-saturation body colors
│   ├── keyword-sourcing.md           # OPTIONAL pre-step: keyword input contract
│   └── delivery-pipeline.md          # Miora / OCR / Eagle / canvas / ZIP pitfalls
├── scripts/
│   ├── batch_download.py             # signedUrl -> local PNGs
│   ├── ocr_check.py                  # tesseract triage
│   ├── make_contact_sheet.py         # batch visual review sheet
│   ├── eagle_import.py               # bulk import into Eagle
│   └── zip_utf8.py                   # UTF-8 filenames + archive verification
├── history/                          # deprecated experiments, READ ONLY
│   ├── color-theory-monochrome.md    # why bright accent blocks were rejected
│   ├── soft-bright-accent.md
│   ├── white-background-conversion.md
│   ├── monochrome_accent.py
│   └── white_background.py
└── samples/                          # 16 showcase images: 5 GPU + 8 human + 3 keyword
```

## Use as an agent skill

Copy the folder into your skills directory (`~/.workbuddy/skills/`, `~/.config/agents/skills/`, `.agents/skills/` in a project). The skill triggers on requests like "make a comic-style illustration series", "gray editorial ink drawings", "B300 visuals", or "keyword-driven image set".

The core abstraction is **fixed style + per-image scene spec**:

| Layer | What is fixed | What varies |
|---|---|---|
| Style token | pure white, ink lines, grey washes, ONE orange-red focus, no text, 16:9 | nothing |
| Subject profile | A: eight visible GPU cards; B: people/relationship carries the concept | view, composition, body color |
| Scene spec | the fields to fill (who does what to whom, key prop, orange-red focus, misreading to avoid) | values per keyword |
| Output spec | size, safe margin, background | delivered filename |

Do not swap the subject noun only (`GPU server` → `trust`) — that yields pretty but unreadable images. Write the full scene spec.

## Use by hand

1. Write `plan.md`: stable ID, keyword, source, one-sentence meaning, scene spec, orange-red focus, filename.
2. Assemble prompt from `references/prompt-template.md`; load the matching `subject-*.md`.
3. Generate 2–3 samples first. Gate: subject readable, pure white, single orange-red focus, props not stealing the scene.
4. Generate in batches of 5–10; download each batch immediately.
5. OCR triage → visual review → redo only failed images → contact sheet check.
6. Import to Eagle, build UTF-8 ZIP, deliver canvas first.

## Visual decisions (verified, not guessed)

- **Pure white, not paper**: the original off-white `#EFE7DB` produced beige tint, paper texture and dark corners. Final decision: `#FFFFFF` with explicit `no beige or off-white tint, no paper texture`.
- **No bright accent blocks**: multiple experiments (high-saturation, pastel, single-hue, orange+blue) were all rejected as "too abstract". Final: original grey washes + the image's own low-saturation orange-red only.
- **One orange-red focus, not one color block**: a single visual focus region; small broken strokes within an object are fine, scattered orange nodes are not.
- **Style token alone does not guarantee consistency**: always review the contact sheet; keep reference samples.

## Verification

```bash
python3 scripts/zip_utf8.py <image_dir> <out.zip>   # includes archive-name verification
python3 scripts/make_contact_sheet.py <image_dir> <sheet.png> 3
python3 scripts/ocr_check.py <image_dir>            # triage only; human review required
```

## Provenance & privacy

- Style reverse-engineered from 112 verified outputs across six result groups: B300 sociology 10, glossary 20, extended 50, chapter 2 10, tweet topics 10, keyword set 12.
- `keyword-sourcing.md` describes an OPTIONAL local note-mining adapter. This repo contains no personal notes, credentials, private paths, raw frequency tables, or private topic lists.
- Sample images are abstract metaphors with no personal data; replace them before commercial use.

## 四问速览 · Four questions

| 问 | 答 |
|---|---|
| **Problem** | 同一套漫画风格每次都要重新描述「纯白背景 + 灰调线稿 + 单处橙红 + 无文字」，而且换主题后服务器角度颜色全锁死、关键词靠编。本技能把风格与主体分离，并把验收/交付固化成脚本 |
| **Scenario → Outcome** | 系列化配图、商业观察长文插图、术语词典、推特话题图文、关键词驱动图集——说「用 editorial-comic-style 出一套」即得规划模板、主体 profile、提示词和交付链 |
| **Architecture** | SKILL.md（规则优先级 + workflow）→ references（风格 / 两类主体 / 色板 / 候选隐喻 / 可选选题）→ scripts（下载 / OCR / 联系表 / Eagle / UTF-8 ZIP）→ history（废弃实验，只读）→ samples（视觉锚点） |
| **Value & Reuse** | ① 风格 token 与主体 profile 分离，扩主题不动风格；② 纯白/无亮色块/单焦点是实测终版，不再踩坑；③ 中文文件名 ZIP、OCR 分诊、局部重做是实测工程坑；④ 112 张验收成果覆盖 GPU 与人物两类主体 |
