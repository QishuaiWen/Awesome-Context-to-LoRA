#!/usr/bin/env python3
"""Check duplicate external URLs in the curated README."""
from pathlib import Path
import re
import sys

text = Path("README.md").read_text(encoding="utf-8")
# The Start here table is navigation; its links intentionally repeat entry links.
text = re.sub(r"^## Start here.*?(?=^## )", "", text, flags=re.S | re.M | re.I)
urls = re.findall(r"\]\((https?://[^)]+)\)", text)
seen = {}
duplicates = []
for url in urls:
    if url in seen:
        duplicates.append(url)
    else:
        seen[url] = True
if duplicates:
    print("Duplicate URLs:")
    print("\n".join(sorted(set(duplicates))))
    sys.exit(1)
print(f"Checked {len(urls)} external Markdown URLs; no duplicates found.")
