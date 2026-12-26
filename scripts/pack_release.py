#!/usr/bin/env python3
"""Rebuild the 3D Plants release zip with license and attribution files.

Usage:
    python3 scripts/pack_release.py [--src PATH] [--out PATH]

The source zip is the resource pack archive (default:
IcEcReam-3D-Plants-v1.1.0.zip at the repository root). The output zip keeps
every resource-pack entry, rewrites pack.mcmeta's description to drop the
"ITRP Shader Compatible" certification wording, and adds LICENSE,
LICENSE-SUMMARY.md and CREDITS.md at the zip root.
"""

import argparse
import hashlib
import json
import os
import sys
import zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DEFAULT_SRC = os.path.join(ROOT, "IcEcReam-3D-Plants-v1.1.0.zip")
DEFAULT_OUT = os.path.join(ROOT, "dist", "IcEcReam-3D-Plants-v1.1.0.zip")
EXTRA_FILES = ["LICENSE", "LICENSE-SUMMARY.md", "CREDITS.md"]
DESCRIPTION = (
    "3D Plants v1.1.0 \u00b7 Lightweight & Low-End Friendly \u00b7 "
    "tested with iterationRP 0.8.31 (unofficial)"
)


def build(src_path: str, out_path: str) -> None:
    if not os.path.exists(src_path):
        raise SystemExit(f"source zip not found: {src_path}")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    tmp_path = out_path + ".tmp"

    with zipfile.ZipFile(src_path, "r") as src, zipfile.ZipFile(
        tmp_path, "w", compression=zipfile.ZIP_DEFLATED
    ) as dst:
        for info in src.infolist():
            data = src.read(info.filename)
            if info.filename == "pack.mcmeta":
                meta = json.loads(data.decode("utf-8"))
                meta.setdefault("pack", {})["description"] = DESCRIPTION
                data = (json.dumps(meta, ensure_ascii=False, indent=2) + "\n").encode("utf-8")
            if info.filename in EXTRA_FILES:
                continue
            dst.writestr(info, data)

        for name in EXTRA_FILES:
            path = os.path.join(ROOT, name)
            if not os.path.exists(path):
                raise SystemExit(f"missing required notice file: {path}")
            dst.write(path, arcname=name)

    os.replace(tmp_path, out_path)

    with zipfile.ZipFile(out_path) as check:
        names = set(check.namelist())
        missing = [n for n in EXTRA_FILES if n not in names]
        if missing:
            raise SystemExit(f"packaged zip missing: {missing}")
        bad = [n for n in names if n.lower().endswith((".fsh", ".vsh", ".glsl"))]
        if bad:
            raise SystemExit(f"unexpected shader files in resource pack: {bad}")
        meta = json.loads(check.read("pack.mcmeta").decode("utf-8"))
        if "ITRP Shader Compatible" in meta.get("pack", {}).get("description", ""):
            raise SystemExit("pack.mcmeta still carries the old compatibility claim")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--src", default=DEFAULT_SRC)
    parser.add_argument("--out", default=DEFAULT_OUT)
    args = parser.parse_args()
    build(args.src, args.out)
    digest = hashlib.sha256(open(args.out, "rb").read()).hexdigest()
    print(f"wrote {args.out}")
    print(f"sha256 {digest}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
