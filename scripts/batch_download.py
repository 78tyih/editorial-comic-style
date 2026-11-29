#!/usr/bin/env python3
"""批量下载 Miora 生成的 signedUrl。

用法:
    python3 batch_download.py <json_path> [output_dir]

JSON 格式:
    {"01-name.png": "https://...signedUrl...", "02-name.png": "https://..."}

Miora 返回的 cos-internal 内网域名不可达，脚本会自动替换为公网域名。
"""
import json
import os
import sys
import urllib.request

INTERNAL_HOST = "cos-internal.ap-guangzhou.tencentcos.cn"
PUBLIC_HOST = "cos.ap-guangzhou.myqcloud.com"


def main():
    if len(sys.argv) < 2:
        print("usage: batch_download.py <json_path> [output_dir]", file=sys.stderr)
        sys.exit(2)

    json_path = sys.argv[1]
    out_dir = sys.argv[2] if len(sys.argv) > 2 else os.path.dirname(os.path.abspath(json_path))

    with open(json_path, encoding="utf-8") as f:
        items = json.load(f)

    os.makedirs(out_dir, exist_ok=True)
    ok, fail = 0, 0
    for name, url in items.items():
        url = url.replace(INTERNAL_HOST, PUBLIC_HOST)
        target = os.path.join(out_dir, name)
        try:
            urllib.request.urlretrieve(url, target)
            size = os.path.getsize(target)
            print(f"OK   {name}  {size}")
            ok += 1
        except Exception as exc:
            print(f"FAIL {name}  {exc}")
            fail += 1

    print(f"\nDone: {ok} ok, {fail} failed")


if __name__ == "__main__":
    main()
