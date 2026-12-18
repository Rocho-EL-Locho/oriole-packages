#!/usr/bin/env python3
"""merge.py PUBLISHED NEW OUT: the published packages, with every package that has a new build replaced by it."""
import importlib.util
import os
import shutil
import sys

spec = importlib.util.spec_from_file_location("collect", os.path.join(os.path.dirname(__file__), "collect.py"))
collect = importlib.util.module_from_spec(spec)
spec.loader.exec_module(collect)


def main():
    published, new, out = sys.argv[1:4]
    os.makedirs(out, exist_ok=True)
    fresh = {collect.pkginfo(os.path.join(new, f))["pkgname"]: os.path.join(new, f)
             for f in os.listdir(new) if f.endswith(".apk")}
    for f in sorted(os.listdir(published)):
        if f.endswith(".apk") and collect.pkginfo(os.path.join(published, f))["pkgname"] not in fresh:
            shutil.copy(os.path.join(published, f), out)
    for name, p in sorted(fresh.items()):
        shutil.copy(p, out)
        print("new: " + os.path.basename(p))


if __name__ == "__main__":
    main()
