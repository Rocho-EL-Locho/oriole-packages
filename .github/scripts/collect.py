#!/usr/bin/env python3
"""collect.py PACKAGES_DIR OUT NAME...: copy the newest built apk of each origin NAME (and its subpackages) to OUT."""
import io
import os
import shutil
import sys
import tarfile
import zlib


def pkginfo(path):
    data = open(path, "rb").read()
    pos = 0
    for _ in range(3):                       # signature, control, data
        d = zlib.decompressobj(wbits=31)
        d.decompress(data[pos:])
        end = len(data) - len(d.unused_data)
        with tarfile.open(fileobj=io.BytesIO(zlib.decompress(data[pos:end], wbits=31))) as t:
            try:
                text = t.extractfile(".PKGINFO").read().decode()
                return dict(line.split(" = ", 1) for line in text.splitlines() if " = " in line)
            except KeyError:
                pass
        pos = end
    return {}


def main():
    src, out, names = sys.argv[1], sys.argv[2], set(sys.argv[3:])
    best = {}
    for root, _, files in os.walk(src):
        for f in files:
            if f.endswith(".apk") and "/aarch64" in root:
                p = os.path.join(root, f)
                info = pkginfo(p)
                if info.get("origin") in names and "-dbg-" not in f:
                    key = info["pkgname"]
                    if key not in best or os.path.getmtime(p) > os.path.getmtime(best[key]):
                        best[key] = p
    missing = names - {pkginfo(p).get("origin") for p in best.values()}
    if missing:
        sys.exit("not built: " + " ".join(sorted(missing)))
    for p in best.values():
        shutil.copy(p, out)
        print(os.path.basename(p))


if __name__ == "__main__":
    main()
