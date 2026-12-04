# Name: Prabhav Mittal
# Checks every local href/src in the .html files of a folder and reports broken ones.
import os, re, sys

root = sys.argv[1] if len(sys.argv) > 1 else "."
broken = 0
for folder, _, files in os.walk(root):
    for f in files:
        if not f.endswith(".html"):
            continue
        path = os.path.join(folder, f)
        text = open(path, encoding="utf-8").read()
        for link in re.findall(r'(?:href|src)="([^"]+)"', text):
            if link.startswith(("http", "mailto:", "#", "data:")):
                continue
            target = os.path.join(folder, link.split("#")[0].split("?")[0])
            if not os.path.exists(target):
                print(f"BROKEN: {path} -> {link}")
                broken += 1
print(f"Done. Broken links: {broken}")
