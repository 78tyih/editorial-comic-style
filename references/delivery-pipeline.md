# 交付链路 · 参数与坑

## Miora 生图与下载

- 生图工具：`mcp__miora__miora_text_to_image`，前置 `connect_cloud_service`。
- 返回常有 `signedUrl` 而无本地路径（hint: Local download failed）。
- 域名替换：`cos-internal.ap-guangzhou.tencentcos.cn` → `cos.ap-guangzhou.myqcloud.com`。
- 公网域名 `cos.ap-guangzhou.tencentcos.cn` 也可用。
- 凭证失效报 `AUTH_INVALID_TEMP_KEY` → 重新取凭证重试，不要写进文件。

批量下载脚本：

```bash
python3 scripts/batch_download.py '<json文件路径>'
```

JSON 格式：`{"01-name.png": "https://...", "02-name.png": "https://..."}`

## OCR 验收

- 工具本机路径：`/opt/homebrew/bin/tesseract`
- 命令：`tesseract <file> stdout -l eng`
- 批量脚本：`python3 scripts/ocr_check.py <图片目录>`
- **OCR 只是分诊，不是判定**：线稿纹理常被识别成乱码字母。逐张看图复核，只有真的可读字母/数字/签名才算不合格。
- **OCR 未命中也不代表合格**：人物结构、主体表达、构图重复都要靠视觉复核。
- 实测：50 张里 7 张命中全为噪声；12 张里 2 张命中全为噪声。但不要因此忽略命中项。
- 验收顺序：自动检查 → OCR 可疑清单 → 逐张视觉复核 → 仅重做失败项 → 返工图与整批一致性复核 → 重新打包。
- 联系表：`python3 scripts/make_contact_sheet.py <图片目录> <总览.png>`，用于查重复构图和色调漂移。

## Eagle 入库

Eagle 本地 API：`http://127.0.0.1:41595`

创建文件夹（注意参数名是 `folderName`，不是 `name`）：

```bash
curl -s -X POST http://127.0.0.1:41595/api/folder/create \
  -H 'Content-Type: application/json' \
  -d '{"folderName":"新文件夹名","parent":"父文件夹ID"}'
```

导入图片：

```bash
curl -s -X POST http://127.0.0.1:41595/api/item/addFromPath \
  -H 'Content-Type: application/json' \
  -d '{"path":"/绝对路径/图.png","name":"标题","folderId":"目标文件夹ID"}'
```

批量脚本：`python3 scripts/eagle_import.py <图片目录> <folderId> [标题前缀]`

**坑**：`api/item/list?folderId=...` 过滤不可靠，会返回全库。用返回条目的 `folders[]` 字段核对归属。

## Miora 画布

- 建画布：`mcp__miora__miora_write_canvas`，action=create，items 里每个 `source_path` 用绝对路径。
- 工具会把图复制成 `<画布名>_assets/`，返回 `copied_assets`。
- 交付时必须：先 `present_files`（画布路径放首位，后面跟全部 `copied_assets`），再 `miora_open_canvas`。
- 只把 `copied_assets` 给 present_files，不要给原始下载路径——那些在隐藏目录，不会生成卡片。

## ZIP 打包

```bash
python3 scripts/zip_utf8.py <图片目录> <输出.zip> [显式文件名1 文件名2 ...]
```

脚本用 Python `zipfile` 写入并回读校验：归档名与清单逐项一致、无重名、`testzip()` 通过。

**坑 1**：当前环境实测系统 `zip` 命令打中文文件名会乱码（`unzip -l` 和 Python `zipfile.namelist()` 都显示 mojibake）。不要扩大成所有 macOS 版本必然如此，但当前环境一律用脚本。

**坑 2**：用 `zip -j` 会把旧版和最终版一起打进去。必须显式列最终清单，或确认目录里只有最新版。局部重做后要检查 ZIP 是否仍指向旧图。

**坑 3**：中文文件名还要注意 `/ :` 等保留字符、macOS Unicode 规范化差异、文件名与 Eagle 标题的一一映射——靠清单校验，不靠肉眼。

## 工作目录约定

- 图片原始文件：工作区下 `<主题>/`
- ZIP：`工作区/deliverables/`
- 规划清单：`<主题>-plan.md`
- 画布：工作区根目录 `<主题>.miora`
