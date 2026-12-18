"""Sanity checks for the generated CustomTunnel VPN pages."""
import html as htmllib
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://highspeedstudios.space"
PLAY = "https://play.google.com/store/apps/details?id=com.customtunnel.aiotunnelvpn"

SLUGS = [
    "ssh-tunnel-android",
    "vless-vs-vmess",
    "v2ray-client-android",
    "wireguard-vs-openvpn-android",
    "split-tunneling-android",
    "vpn-not-connecting-android",
    "slowdns-dnstt-android",
]
PAGES = [("customtunnel/", "customtunnel/index.html")] + [
    ("customtunnel/%s/" % s, "customtunnel/%s/index.html" % s) for s in SLUGS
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
    if href.startswith("#") or href.startswith("mailto:") or href.startswith("javascript:"):
        return None
    href = href.split("#")[0].split("?")[0]
    if not href:
        return None
    p = href.lstrip("/")
    full = os.path.join(ROOT, p.replace("/", os.sep))
    if os.path.isdir(full):
        full = os.path.join(full, "index.html")
    return full


def is_external(href):
    return href.startswith("http") and not href.startswith(SITE)


for route, rel in PAGES:
    path = os.path.join(ROOT, rel.replace("/", os.sep))
    if not os.path.exists(path):
        problems.append("%s: missing file" % rel)
        continue
    page = open(path, encoding="utf-8").read()
    name = route
    is_hub = rel == "customtunnel/index.html"

    t = re.search(r"<title>(.*?)</title>", page, re.S)
    title = htmllib.unescape(t.group(1)) if t else ""
    d = re.search(r'<meta name="description" content="(.*?)" />', page, re.S)
    desc = htmllib.unescape(d.group(1)) if d else ""
    c = re.search(r'<link rel="canonical" href="(.*?)" />', page)
    canon = c.group(1) if c else ""
    h1s = re.findall(r"<h1[^>]*>(.*?)</h1>", page, re.S)
    h1_plain = re.sub(r"<[^>]+>", "", h1s[0]).strip() if h1s else ""

    print("%-44s title=%2d desc=%3d h1=%d canon=%s" % (name, len(title), len(desc), len(h1s), canon or "MISSING"))

    if not (50 <= len(title) <= 57):
        problems.append("%s: title %d chars (need 50-57): %r" % (name, len(title), title))
    if not (137 <= len(desc) <= 161):
        problems.append("%s: description %d chars (need 137-161): %r" % (name, len(desc), desc))
    if len(h1s) != 1:
        problems.append("%s: %d h1 tags" % (name, len(h1s)))
    expected_canon = SITE + "/" + route
    if canon != expected_canon:
        problems.append("%s: canonical %r != %r" % (name, canon, expected_canon))
    if title in seen_titles:
        problems.append("%s: duplicate title with %s" % (name, seen_titles[title]))
    seen_titles[title] = name
    if desc in seen_descs:
        problems.append("%s: duplicate description with %s" % (name, seen_descs[desc]))
    seen_descs[desc] = name
    if h1_plain and h1_plain in seen_h1:
        problems.append("%s: duplicate h1 with %s" % (name, seen_h1[h1_plain]))
    if h1_plain:
        seen_h1[h1_plain] = name

    # Required head metadata
    for needle in [
        'name="viewport"',
        'name="robots" content="index, follow, max-image-preview:large"',
        'property="og:title"',
        'property="og:description"',
        'property="og:url" content="%s"' % expected_canon,
        'property="og:image" content="%s/assets/customtunnel/og.png"' % SITE,
        'property="og:image:width" content="1200"',
        'property="og:image:height" content="630"',
        'name="twitter:card" content="summary_large_image"',
        '<link rel="stylesheet" href="/styles.css" />',
    ]:
        if needle not in page:
            problems.append("%s: missing head metadata %s" % (name, needle))

    # Answer box present (first 3000 chars after <main-ish)
    if 'class="answer"' not in page:
        problems.append("%s: no answer box" % name)

    # JSON-LD
    blocks = re.findall(r'<script type="application/ld\+json">(.*?)</script>', page, re.S)
    types = []
    parsed = []
    for b in blocks:
        try:
            obj = json.loads(b)
        except Exception as e:
            problems.append("%s: bad JSON-LD (%s)" % (name, e))
            continue
        parsed.append(obj)
        types.append(obj.get("@type"))
    print("    json-ld:", ", ".join(str(t) for t in types))

    required = (
        ["MobileApplication", "Organization", "BreadcrumbList", "FAQPage"]
        if is_hub
        else ["Article", "BreadcrumbList", "FAQPage"]
    )
    for r in required:
        if r not in types:
            problems.append("%s: missing JSON-LD type %s" % (name, r))

    by_type = {o.get("@type"): o for o in parsed if isinstance(o, dict)}
    if is_hub and "MobileApplication" in by_type:
        app = by_type["MobileApplication"]
        if app.get("downloadUrl") != PLAY or app.get("installUrl") != PLAY:
            problems.append("%s: MobileApplication downloadUrl/installUrl wrong" % name)
        if app.get("name") != "CustomTunnel VPN":
            problems.append("%s: MobileApplication name wrong" % name)
        if str(app.get("offers", {}).get("price")) != "0":
            problems.append("%s: MobileApplication offer not free" % name)
        for shot in app.get("screenshot", []):
            p = local_path(shot)
            if not p or not os.path.exists(p):
                problems.append("%s: missing schema screenshot %s" % (name, shot))
        feat = " ".join(app.get("featureList", []))
        for proto in ["SSH", "VMess", "VLESS", "REALITY", "Trojan", "Shadowsocks", "WireGuard", "Hysteria 2", "SlowDNS"]:
            if proto not in feat:
                problems.append("%s: featureList missing protocol %s" % (name, proto))

    # FAQ schema mirrors visible Q&A
    visible = re.findall(
        r'<div class="faq-item"><h3>(.*?)</h3><p>(.*?)</p></div>', page, re.S
    )
    visible = [(htmllib.unescape(q), htmllib.unescape(a)) for q, a in visible]
    faq = by_type.get("FAQPage")
    schema_qa = []
    if faq:
        for item in faq.get("mainEntity", []):
            schema_qa.append((item.get("name", ""), item.get("acceptedAnswer", {}).get("text", "")))
    if not visible:
        problems.append("%s: no visible FAQ items" % name)
    if schema_qa != visible:
        problems.append("%s: FAQ schema does not match visible FAQ (%d schema vs %d visible)" % (name, len(schema_qa), len(visible)))

    # Links and images
    for href in re.findall(r'(?:href|src)="([^"]+)"', page):
        if href.startswith("#"):
            if len(href) > 1 and 'id="%s"' % href[1:] not in page:
                problems.append("%s: missing anchor %s" % (name, href))
            continue
        p = local_path(href)
        if p and not os.path.exists(p):
            problems.append("%s: broken %s" % (name, href))

    # Images: alt, dimensions, lazy loading (chrome, badges and SVG icons are exempt)
    for tag in re.findall(r"<img\b[^>]*>", page):
        if "alt=" not in tag:
            problems.append("%s: img without alt: %s" % (name, tag[:80]))
        if any(c in tag for c in ("brand-logo", "dd-icon", "gplay-badge", 'src="/assets/google-play-badge.svg"')):
            continue
        if 'src="/assets/customtunnel/icon-192.png"' in tag:
            continue
        if "width=" not in tag or "height=" not in tag:
            problems.append("%s: img without dimensions: %s" % (name, tag[:100]))
        if ".webp" in tag and 'loading="lazy"' not in tag and 'fetchpriority="high"' not in tag:
            problems.append("%s: content img not lazy: %s" % (name, tag[:100]))

    # Internal link to Play listing + hub
    if PLAY not in page:
        problems.append("%s: missing Google Play link" % name)
    if not is_hub and 'href="/customtunnel/"' not in page:
        problems.append("%s: missing link back to hub" % name)

    # Copy accuracy: removed / unsupported claims must only appear in negative context
    content = re.sub(r"<script\b.*?</script>|<style\b.*?</style>|<header\b.*?</header>|<footer\b.*?</footer>", " ", page, flags=re.S)
    plain = htmllib.unescape(re.sub(r"<[^>]+>", " ", content))
    plain = re.sub(r"\s+", " ", plain)
    negative = re.compile(r"\b(not|no|never|unsupported|doesn't|does not|cannot|can't)\b", re.I)

    for term in ["Psiphon", "OpenVPN"]:
        for m in re.finditer(term, plain):
            start = max(0, m.start() - 110)
            end = min(len(plain), m.end() + 110)
            window = plain[start:end]
            if term == "OpenVPN" and route == "customtunnel/wireguard-vs-openvpn-android/":
                # This comparison guide discusses OpenVPN as a competitor by design.
                continue
            if not negative.search(window):
                problems.append("%s: positive/unclear mention of %s: ...%s..." % (name, term, window.strip()))
    if route == "customtunnel/wireguard-vs-openvpn-android/":
        if not re.search(r"(does not include|does not support|not supported)[^.]{0,80}OpenVPN", plain, re.I):
            problems.append("%s: must state that CustomTunnel VPN does not support OpenVPN" % name)
    for term in ["home-screen widget", "widget", "scheduled", "schedule"]:
        for m in re.finditer(term, plain, re.I):
            start = max(0, m.start() - 110)
            end = min(len(plain), m.end() + 110)
            window = plain[start:end]
            if not negative.search(window):
                problems.append("%s: possible removed-feature claim (%s): ...%s..." % (name, term, window.strip()))
    for m in re.finditer(r"auto-?start|on boot|at boot", plain, re.I):
        start = max(0, m.start() - 110)
        end = min(len(plain), m.end() + 110)
        window = plain[start:end]
        if not negative.search(window):
            problems.append("%s: possible boot-autostart claim: ...%s..." % (name, window.strip()))

# Hub-specific structure checks
hub_path = os.path.join(ROOT, "customtunnel", "index.html")
if os.path.exists(hub_path):
    hub = open(hub_path, encoding="utf-8").read()
    if "msvalidate.01" not in hub or "4D90D495615C469F73E303C7FD6B0A62" not in hub:
        problems.append("hub: missing Bing msvalidate meta")
    for s in SLUGS:
        if 'href="/customtunnel/%s/"' % s not in hub:
            problems.append("hub: missing link to guide %s" % s)
# Guide cross-links
for s in SLUGS:
    p = os.path.join(ROOT, "customtunnel", s, "index.html")
    if not os.path.exists(p):
        continue
    g = open(p, encoding="utf-8").read()
    for other in SLUGS:
        if other == s:
            continue
        if 'href="/customtunnel/%s/"' % other in g:
            break
    else:
        problems.append("customtunnel/%s/: no cross-links to other guides" % s)

# OG asset dimensions
og = os.path.join(ROOT, "assets", "customtunnel", "og.png")
if not os.path.exists(og):
    problems.append("missing assets/customtunnel/og.png")
else:
    try:
        from PIL import Image
        im = Image.open(og)
        if im.size != (1200, 630):
            problems.append("og.png size %s != 1200x630" % (im.size,))
    except Exception as e:
        problems.append("og.png check failed: %s" % e)

print()
if problems:
    print("PROBLEMS:")
    for p in problems:
        print(" -", p)
    sys.exit(1)
print("all checks passed")
