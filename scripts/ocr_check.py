#!/usr/bin/env python3
"""批量 OCR 检测图片中是否有文字。

用法:
    python3 ocr_check.py <图片目录> [tesseract路径]

OCR 命中只是"可疑"，必须逐张看图复核。线稿纹理常被识别成乱码字母。
"""
import os
import re
import subprocess
import sys

DEFAULT_TESS = "/opt/homebrew/bin/tesseract"


def main():
    if len(sys.argv) < 2:
        print("usage: ocr_check.py <image_dir> [tesseract_path]", file=sys.stderr)
        sys.exit(2)

    img_dir = sys.argv[1]
    tess = sys.argv[2] if len(sys.argv) > 2 else DEFAULT_TESS

    files = sorted(
        f for f in os.listdir(img_dir)
        if f.lower().endswith((".png", ".jpg", ".jpeg", ".webp"))
    )
    print(f"total {len(files)} images\n")

    flagged = []
    for name in files:
        path = os.path.join(img_dir, name)
        result = subprocess.run(
            [tess, path, "stdout", "-l", "eng"],
            capture_output=True, text=True,
        )
        text = re.sub(r"\s+", " ", result.stdout).strip()
        if text:
            flagged.append(name)
            print(f"{name} | {text[:160]}")

    print(f"\nflagged {len(flagged)} / {len(files)} — review these visually")


if __name__ == "__main__":
    main()
