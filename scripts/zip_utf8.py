#!/usr/bin/env python3
"""UTF-8 中文文件名 ZIP 打包 + 校验。

用法:
    python3 zip_utf8.py <图片目录或文件清单> <输出.zip> [文件名1 文件名2 ...]

给定目录时打包目录内全部 .png/.jpg/.jpeg/.webp；
给定显式文件名清单时只打清单里的文件（推荐，避免混入旧版）。

当前环境实测：macOS 自带 zip 命令打中文文件名会产生 mojibake，
Python zipfile 写入正常。不要扩大成所有 macOS 版本必然如此。
"""
import os
import sys
import zipfile


def pack(files, out_path):
    os.makedirs(os.path.dirname(os.path.abspath(out_path)), exist_ok=True)
    seen = set()
    for f in files:
        base = os.path.basename(f)
        if base in seen:
            raise SystemExit(f"重名文件: {base}")
        seen.add(base)
        if not os.path.isfile(f):
            raise SystemExit(f"文件不存在: {f}")

    with zipfile.ZipFile(out_path, "w", zipfile.ZIP_DEFLATED) as z:
        for f in files:
            z.write(f, arcname=os.path.basename(f))

    # 回读校验
    with zipfile.ZipFile(out_path) as z:
        bad = z.testzip()
        if bad:
            raise SystemExit(f"ZIP 完整性失败: {bad}")
        names = z.namelist()
        expected = [os.path.basename(f) for f in files]
        if names != expected:
            raise SystemExit(f"归档名与清单不一致:\n{names}\n{expected}")
        print(f"OK  {out_path}  {len(names)} files")
        for n in names:
            print("  ", n)


def main():
    if len(sys.argv) < 3:
        print("usage: zip_utf8.py <dir|file1> <out.zip> [more files...]", file=sys.stderr)
        sys.exit(2)
    src, out = sys.argv[1], sys.argv[2]
    rest = sys.argv[3:]
    if rest:
        files = rest
    elif os.path.isdir(src):
        files = [
            os.path.join(src, f)
            for f in sorted(os.listdir(src))
            if f.lower().endswith((".png", ".jpg", ".jpeg", ".webp"))
        ]
    else:
        files = [src]
    if not files:
        raise SystemExit("没有可打包的文件")
    pack(files, out)


if __name__ == "__main__":
    main()
