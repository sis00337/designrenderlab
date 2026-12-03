#!/usr/bin/env python3
"""Fix the redirect pages: point every absolute reference at the new home and
keep exactly one canonical link per page."""
import re
from pathlib import Path

OLD = "https://sis00337.github.io/designrenderlab"
NEW = "https://designrenderlab.github.io"

files = [p for p in Path(".").glob("*.html") if p.name != "404.html"]
files += sorted(Path("posts").rglob("*.html"))

for path in files:
    text = path.read_text(encoding="utf-8")
    text = text.replace(OLD, NEW)
    lines = text.split("\n")
    seen_canonical = False
    out = []
    for line in lines:
        if 'rel="canonical"' in line:
            if seen_canonical:
                continue
            seen_canonical = True
        out.append(line)
    text = "\n".join(out)
    path.write_text(text, encoding="utf-8")
    print("fixed", path.as_posix())
