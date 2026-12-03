#!/usr/bin/env python3
"""One-off: turn the old sis00337.github.io/designrenderlab pages into
redirects to the same page under https://designrenderlab.github.io/.

Each page gets a canonical link at the new address, a zero-second meta
refresh to it, and a visible banner telling a visitor the site has moved.
"""
from pathlib import Path

OLD_BASE = "/designrenderlab"
NEW_BASE = "https://designrenderlab.github.io"

BANNER = (
    '<div style="position:relative;z-index:9999;background:#0f172a;color:#f8fafc;'
    'font:14px/1.5 -apple-system,BlinkMacSystemFont,Segoe UI,Roboto,sans-serif;'
    'padding:12px 18px;text-align:center">'
    'This site has moved to '
    '<a href="{url}" style="color:#6ee7b7;text-decoration:underline">{url}</a>'
    ' — you will be taken there in a moment.'
    "</div>\n"
)


def page_files():
    for p in sorted(Path(".").glob("*.html")):
        if p.name != "404.html":
            yield p
    for p in sorted(Path("posts").rglob("*.html")):
        yield p


def target_for(path: Path) -> str:
    rel = path.as_posix()
    if rel == "index.html":
        return NEW_BASE + "/"
    if rel.endswith("/index.html"):
        return NEW_BASE + "/" + rel[: -len("index.html")]
    return NEW_BASE + "/" + rel


changed = 0
for path in page_files():
    text = path.read_text(encoding="utf-8")
    if "has moved to https://designrenderlab.github.io" in text:
        continue
    url = target_for(path)
    head_add = (
        f'<link rel="canonical" href="{url}">\n'
        f'<meta http-equiv="refresh" content="0; url={url}">\n'
    )
    if "</head>" not in text or "<body" not in text:
        continue
    text = text.replace("</head>", head_add + "</head>", 1)
    body_start = text.index("<body")
    body_open_end = text.index(">", body_start) + 1
    text = (
        text[:body_open_end]
        + "\n"
        + BANNER.format(url=url)
        + text[body_open_end:]
    )
    path.write_text(text, encoding="utf-8")
    changed += 1
    print("redirected", path.as_posix(), "->", url)

print("files changed:", changed)
