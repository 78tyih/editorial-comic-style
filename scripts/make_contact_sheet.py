#!/usr/bin/env python3
"""把一批图拼成缩略图总览，用于整批视觉复核。

用法:
    python3 make_contact_sheet.py <图片目录> <输出.png> [列数]

默认 3 列，缩略图 400x225，下方标文件名。
用途：检查重复构图、色调漂移、漏图；不是交付物，是内部验收工具。
"""
import os
import sys
from PIL import Image, ImageDraw


def main():
    if len(sys.argv) < 3:
        print("usage: make_contact_sheet.py <image_dir> <out.png> [cols]", file=sys.stderr)
        sys.exit(2)
    img_dir, out = sys.argv[1], sys.argv[2]
    cols = int(sys.argv[3]) if len(sys.argv) > 3 else 3
    files = sorted(
        f for f in os.listdir(img_dir)
        if f.lower().endswith((".png", ".jpg", ".jpeg", ".webp"))
    )
    if not files:
        raise SystemExit("目录内没有图片")

    tw, th, label_h = 400, 225, 24
    rows = (len(files) + cols - 1) // cols
    sheet = Image.new("RGB", (tw * cols, (th + label_h) * rows), "white")
    draw = ImageDraw.Draw(sheet)

    for i, name in enumerate(files):
        im = Image.open(os.path.join(img_dir, name)).convert("RGB")
        im.thumbnail((tw, th))
        x, y = (i % cols) * tw, (i // cols) * (th + label_h)
        sheet.paste(im, (x + (tw - im.width) // 2, y))
        draw.text((x + 6, y + th + 4), name, fill="#333")

    os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
    sheet.save(out, optimize=True)
    print(f"OK  {out}  {len(files)} images  {cols}x{rows}")


if __name__ == "__main__":
    main()
