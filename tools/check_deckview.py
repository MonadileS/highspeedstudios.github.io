"""Sanity checks for the generated DeckView pages."""
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://highspeedstudios.space"

PAGES = ["deckview/index.html"] + [
    "deckview/%s/index.html" % s
    for s in [
        "open-pptx-on-android",
        "pptx-wont-open-android",
        "view-powerpoint-without-office",
        "present-pptx-from-phone",
        "offline-pptx-viewer",
        "pptx-vs-ppt",
    ]
]

problems = []
seen_titles = {}
seen_descs = {}
seen_h1 = {}


def local_path(href):
    if href.startswith("http"):
        if not href.startswith(SITE):
            return None
        href = href[len(SITE):]
    if href.startswith("#") or href.startswith("mailto:"):
        return None
    href = href.split("#")[0].split("?")[0]
    if not href:
        return None
    p = href.lstrip("/")
    full = os.path.join(ROOT, p.replace("/", os.sep))
    if os.path.isdir(full):
        full = os.path.join(full, "index.html")
    return full


for rel in PAGES:
    path = os.path.join(ROOT, rel.replace("/", os.sep))
    html = open(path, encoding="utf-8").read()
    name = rel

    t = re.search(r"<title>(.*?)</title>", html, re.S)
    title = t.group(1) if t else ""
    d = re.search(r'<meta name="description" content="(.*?)" />', html, re.S)
    desc = d.group(1) if d else ""
    c = re.search(r'<link rel="canonical" href="(.*?)" />', html)
    canon = c.group(1) if c else ""
    h1s = re.findall(r"<h1[^>]*>(.*?)</h1>", html, re.S)

    print("%-52s title=%3d desc=%3d h1=%d canon=%s" % (name, len(title), len(desc), len(h1s), canon or "MISSING"))
    if len(title) > 65:
        problems.append("%s: title %d chars" % (name, len(title)))
    if not (110 <= len(desc) <= 165):
        problems.append("%s: description %d chars" % (name, len(desc)))
    if len(h1s) != 1:
        problems.append("%s: %d h1 tags" % (name, len(h1s)))
    if not canon:
        problems.append("%s: no canonical" % name)
    if title in seen_titles:
        problems.append("%s: duplicate title with %s" % (name, seen_titles[title]))
    seen_titles[title] = name
    if desc in seen_descs:
        problems.append("%s: duplicate description with %s" % (name, seen_descs[desc]))
    seen_descs[desc] = name
    if h1s and h1s[0] in seen_h1:
        problems.append("%s: duplicate h1 with %s" % (name, seen_h1[h1s[0]]))
    if h1s:
        seen_h1[h1s[0]] = name

    # JSON-LD
    blocks = re.findall(r'<script type="application/ld\+json">(.*?)</script>', html, re.S)
    types = []
    for b in blocks:
        try:
            obj = json.loads(b)
        except Exception as e:
            problems.append("%s: bad JSON-LD (%s)" % (name, e))
            continue
        types.append(obj.get("@type"))
    print("    json-ld:", ", ".join(str(t) for t in types))

    # links and images
    # links and images
    for href in re.findall(r'(?:href|src)="([^"]+)"', html):
        if href.startswith("#") and len(href) > 1:
            if 'id="%s"' % href[1:] not in html:
                problems.append("%s: missing anchor %s" % (name, href))
            continue
        p = local_path(href)
        if p and not os.path.exists(p):
            problems.append("%s: broken %s" % (name, href))

print()
if problems:
    print("PROBLEMS:")
    for p in problems:
        print(" -", p)
    sys.exit(1)
print("all checks passed")
