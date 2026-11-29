#!/usr/bin/env python3
"""批量导入图片到 Eagle 文件夹。

用法:
    python3 eagle_import.py <图片目录> <folderId> [标题前缀]

Eagle API: http://127.0.0.1:41595
"""
import json
import os
import sys
import urllib.request

API = "http://127.0.0.1:41595"


def post(path, payload):
    req = urllib.request.Request(
        API + path,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json"},
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.load(resp)


def verify(folder_id):
    with urllib.request.urlopen(API + "/api/item/list", timeout=30) as resp:
        data = json.load(resp)
    return sum(
        1 for item in data.get("data", [])
        if folder_id in item.get("folders", [])
    )


def main():
    if len(sys.argv) < 3:
        print("usage: eagle_import.py <image_dir> <folderId> [title_prefix]", file=sys.stderr)
        sys.exit(2)

    img_dir = sys.argv[1]
    folder_id = sys.argv[2]
    prefix = sys.argv[3] if len(sys.argv) > 3 else "配图"

    files = sorted(
        f for f in os.listdir(img_dir)
        if f.lower().endswith((".png", ".jpg", ".jpeg", ".webp"))
    )

    for i, name in enumerate(files, 1):
        title = f"{prefix} {i:02d}｜{os.path.splitext(name)[0]}"
        try:
            res = post("/api/item/addFromPath", {
                "path": os.path.join(img_dir, name),
                "name": title,
                "folderId": folder_id,
            })
            print(i, res.get("status"))
        except Exception as exc:
            print(i, "ERROR", exc)

    print(f"\nfolder verified: {verify(folder_id)} items")


if __name__ == "__main__":
    main()
