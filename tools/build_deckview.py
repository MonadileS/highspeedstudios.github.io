# Builds the DeckView app hub and the problem-guide pages.
# Run from the repo root:  python tools/build_deckview.py
import json
import os
from html import escape

from deckview_guides import GUIDES

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://highspeedstudios.space"
BASE = SITE + "/deckview/"
PLAY = "https://play.google.com/store/apps/details?id=com.deckview.pptxviewer"
DEV_PAGE = "https://play.google.com/store/apps/developer?id=HighSpeedStudios"
PRIVACY = "/deckview/privacy-policy.html"
UPDATED = "2026-12-18"
UPDATED_HUMAN = "18 December 2026"
BING = "4D90D495615C469F73E303C7FD6B0A62"

ORG = {
    "@type": "Organization",
    "@id": SITE + "/#org",
    "name": "HighSpeedStudios",
    "url": SITE + "/",
    "logo": {"@type": "ImageObject", "url": SITE + "/assets/HighSpeedStudios_logo.svg"},
    "email": "moodesigner.99@gmail.com",
    "sameAs": [DEV_PAGE],
    "contactPoint": {
        "@type": "ContactPoint",
        "contactType": "customer support",
        "email": "moodesigner.99@gmail.com",
    },
}

APP_ID = BASE + "#app"


def attr(s):
    return escape(s, quote=True)


def ld(obj):
    return '<script type="application/ld+json">\n' + json.dumps(obj, ensure_ascii=False, indent=2) + "\n</script>"


def crumbs(items):
    """items: [(label, href|None), ...] last is current."""
    lis = []
    for i, (label, href) in enumerate(items):
        if href:
            lis.append('<a href="%s">%s</a>' % (href, escape(label)))
        else:
            lis.append('<span aria-current="page">%s</span>' % escape(label))
        if i < len(items) - 1:
            lis.append('<span aria-hidden="true"> / </span>')
    return '<nav class="breadcrumbs" aria-label="Breadcrumb"><div class="container">%s</div></nav>' % "".join(lis)


def crumb_ld(items):
    out = []
    for i, (label, href) in enumerate(items):
        item = {"@type": "ListItem", "position": i + 1, "name": label}
        if href:
            item["item"] = SITE + href if href.startswith("/") else href
        out.append(item)
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": out}


def faq_html(faqs):
    rows = "".join(
        '<div class="faq-item"><h3>%s</h3><p>%s</p></div>' % (escape(q), escape(a))
        for q, a in faqs
    )
    return '<section class="section" id="faq"><div class="container"><div class="article"><h2>Frequently asked questions</h2><div class="faq-list">%s</div></div></div></section>' % rows


def faq_ld(faqs):
    return {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
            for q, a in faqs
        ],
    }


HEAD = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>{title}</title>
  <meta name="description" content="{desc}" />
  <link rel="canonical" href="{url}" />
  <meta name="robots" content="index, follow, max-image-preview:large" />
  <meta name="theme-color" content="#080E1B" />
{extra_meta}
  <meta property="og:type" content="{ogtype}" />
  <meta property="og:site_name" content="HighSpeedStudios" />
  <meta property="og:title" content="{title}" />
  <meta property="og:description" content="{desc}" />
  <meta property="og:url" content="{url}" />
  <meta property="og:image" content="{site}/assets/deckview/og.png" />
  <meta property="og:image:width" content="1200" />
  <meta property="og:image:height" content="630" />
  <meta property="og:image:alt" content="DeckView - PPTX viewer and presenter for Android" />
  <meta name="twitter:card" content="summary_large_image" />
  <meta name="twitter:title" content="{title}" />
  <meta name="twitter:description" content="{desc}" />
  <meta name="twitter:image" content="{site}/assets/deckview/og.png" />
  <link rel="icon" type="image/png" href="/assets/favicon.png" />
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Instrument+Sans:wght@400;500;600&display=swap" rel="stylesheet" />
  <link rel="stylesheet" href="/styles.css" />
</head>
<body>
"""

HEADER = """  <header class="site-header">
    <div class="inner">
      <a href="/"><img class="brand-logo" src="/assets/HighSpeedStudios_logo.svg" alt="HighSpeedStudios" /></a>
      <nav class="nav-links">
        <div class="nav-dropdown">
          <button class="nav-dropdown-btn" aria-haspopup="true" aria-expanded="false">Apps
            <svg class="ico-dropdown" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="m6 9 6 6 6-6"/></svg>
          </button>
          <div class="nav-dropdown-menu" role="menu">
            <a href="/customtunnel/" role="menuitem"><img src="/assets/customtunnel/icon-192.png" alt="" class="dd-icon" /> CustomTunnel VPN</a>
            <a href="/pdfiles-merger.html" role="menuitem"><img src="/assets/pdfiles_merger.png" alt="" class="dd-icon" /> PDFiles Merger</a>
            <a href="/onething-quran.html" role="menuitem"><img src="/assets/onething_quran.png" alt="" class="dd-icon" /> OneThing Quran</a>
            <a href="/deckview/" role="menuitem" aria-current="page"><img src="/assets/deckview/icon-192.png" alt="" class="dd-icon" /> DeckView - PPTX Viewer</a>
          </div>
        </div>
        <a href="/#about">About</a>
        <a href="/privacy-policy.html">Privacy</a>
        <a target="_blank" rel="noopener noreferrer" href="{dev_page}">Google Play</a>
      </nav>
    </div>
  </header>
"""

FOOTER = """  <footer class="site-footer">
    <div class="container">
      <div class="cols cols-5">
        <div>
          <img class="brand-logo" src="/assets/HighSpeedStudios_logo.svg" alt="HighSpeedStudios" />
          <p style="margin-top:16px; max-width:360px;">Independent Android developer crafting focused, privacy-respecting apps for everyday tasks and secure connectivity.</p>
        </div>
        <div>
          <h5>Apps</h5>
          <a href="/customtunnel/">CustomTunnel VPN</a>
          <a href="/pdfiles-merger.html">PDFiles Merger</a>
          <a href="/onething-quran.html">OneThing Quran</a>
          <a href="/deckview/">DeckView</a>
        </div>
        <div>
          <h5>CustomTunnel guides</h5>
          <a href="/customtunnel/ssh-tunnel-android/">SSH tunnel on Android</a>
          <a href="/customtunnel/vless-vs-vmess/">VLESS vs VMess</a>
          <a href="/customtunnel/v2ray-client-android/">V2Ray/Xray client</a>
          <a href="/customtunnel/wireguard-vs-openvpn-android/">WireGuard vs OpenVPN</a>
          <a href="/customtunnel/split-tunneling-android/">Split tunneling</a>
          <a href="/customtunnel/vpn-not-connecting-android/">VPN won't connect</a>
          <a href="/customtunnel/slowdns-dnstt-android/">SlowDNS and dnstt</a>
        </div>
        <div>
          <h5>DeckView guides</h5>
          <a href="/deckview/open-pptx-on-android/">Open a PPTX on Android</a>
          <a href="/deckview/pptx-wont-open-android/">Fix a PPTX that won't open</a>
          <a href="/deckview/view-powerpoint-without-office/">View without Office</a>
          <a href="/deckview/present-pptx-from-phone/">Present from your phone</a>
          <a href="/deckview/offline-pptx-viewer/">Offline viewing</a>
          <a href="/deckview/pptx-vs-ppt/">PPTX vs PPT</a>
        </div>
        <div>
          <h5>Company</h5>
          <a href="/privacy-policy.html">Privacy Policy</a>
          <a href="{privacy}">DeckView privacy</a>
          <a href="mailto:moodesigner.99@gmail.com">Contact</a>
          <a target="_blank" rel="noopener noreferrer" href="{dev_page}">Google Play</a>
        </div>
      </div>
      <p class="copy">&copy; 2026 HighSpeedStudios. All rights reserved. &bull; <a href="/app-ads.txt">app-ads.txt</a> &bull; DeckView package: com.deckview.pptxviewer</p>
    </div>
  </footer>
  <script>
    (function(){var b=document.querySelector('.nav-dropdown-btn'),m=document.querySelector('.nav-dropdown-menu');if(!b||!m)return;b.addEventListener('click',function(e){e.stopPropagation();var o=m.classList.toggle('open');b.setAttribute('aria-expanded',o?'true':'false');});document.addEventListener('click',function(){m.classList.remove('open');b.setAttribute('aria-expanded','false');});})();
  </script>
</body>
</html>
"""


def shell(title, desc, url, body, schema, ogtype="website", extra_meta=""):
    head = HEAD.format(
        title=attr(title), desc=attr(desc), url=url, ogtype=ogtype,
        site=SITE, extra_meta=extra_meta,
    )
    header = HEADER.replace("{dev_page}", DEV_PAGE)
    footer = FOOTER.replace("{dev_page}", DEV_PAGE).replace("{privacy}", PRIVACY)
    scripts = "\n".join(ld(s) for s in schema)
    footer = footer.replace("</body>", scripts + "\n</body>")
    if not url.rstrip("/").endswith("/deckview"):
        # only the hub is the current page in the Apps dropdown
        header = header.replace(' aria-current="page"', "", 1)
    return head + header + "\n" + body + "\n" + footer


def write(rel, html):
    path = os.path.join(ROOT, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote", rel, len(html), "bytes")


# --------------------------------------------------------------------------- hub

HUB_FAQS = [
    ("What is DeckView?",
     "DeckView is a free Android app that opens and presents Microsoft PowerPoint (.pptx) files. It renders slides locally and includes a landscape presentation mode, a slide rail, pinch-to-zoom, and a fullscreen view."),
    ("How do I open a PPTX file on Android?",
     "Install DeckView, tap Import, and pick the .pptx file with Android's file picker. The deck is added to your library, where you can reopen it, resume the last slide, or present it in fullscreen."),
    ("Does DeckView work offline?",
     "Yes. Opening, rendering, and presenting a deck work without an internet connection. Internet access is only used for ads and the consent message."),
    ("Does DeckView upload my PowerPoint files?",
     "No. DeckView opens files through Android's Storage Access Framework and renders them on the device. Slides are not uploaded to HighSpeedStudios or any third-party server."),
    ("Is DeckView free?",
     "Yes. DeckView is free and supported by ads that appear on the library screen only, never inside the presentation viewer."),
    ("Does DeckView support PowerPoint animations?",
     "No. DeckView shows each slide in its final layout; PowerPoint animations and transitions are not replayed."),
    ("Can DeckView edit or convert PPTX files?",
     "No. DeckView is a viewer. It does not create, edit, or convert presentations."),
    ("Does DeckView open .ppt files?",
     "No. DeckView opens .pptx files. Legacy .ppt files from PowerPoint 97-2003 must be saved as .pptx first."),
    ("What Android version does DeckView need?",
     "DeckView requires Android 7.0 (API 24) or newer."),
    ("Can I present to a TV or projector?",
     "DeckView does not include casting. If your phone supports wired video output, a USB-C to HDMI adapter mirrors the screen; otherwise present on the phone itself."),
]

HUB_BODY = """
  <section class="dv-hero">
    <div class="container dv-hero-grid">
      <div>
        <div class="dv-kicker"><img src="/assets/deckview/icon-192.png" alt="" width="34" height="34" /> HighSpeedStudios &middot; Free &middot; Android 7.0+</div>
        <h1>Open and present PowerPoint files on Android</h1>
        <p>DeckView opens .pptx decks in a clean landscape viewer, renders every slide on your phone, and lets you present without a laptop, an account, or an internet connection.</p>
        <div class="cta-row">
          <a class="btn btn-badge" target="_blank" rel="noopener noreferrer" href="PLAYURL">
            <img class="gplay-badge" src="/assets/google-play-badge.svg" alt="Get DeckView on Google Play" width="180" height="52" />
          </a>
          <a class="btn btn-light" href="#how-to-open">How to open a .pptx</a>
        </div>
        <p class="dv-hero-meta">Free with ads on the library screen only &middot; No account &middot; Package com.deckview.pptxviewer</p>
      </div>
      <div class="dv-hero-visual">
        <img src="/assets/deckview/viewer-rail.webp" width="1200" height="540" alt="DeckView presentation mode showing a 14-slide sales proposal with the slide rail open" fetchpriority="high" decoding="async" />
        <p class="dv-hero-caption">Presentation mode with the slide rail open</p>
      </div>
    </div>
  </section>

  <section class="section">
    <div class="container">
      <h2>What DeckView does</h2>
      <p class="lead">One job, done properly: turn a .pptx file into slides you can read and present on the phone you already have.</p>
      <div class="features-grid">
        <div class="feature">
          <h4>Real slide rendering</h4>
          <p>Text, shapes, images, tables, charts, and theme colours are drawn natively on the device, not squeezed into a blurry preview image.</p>
        </div>
        <div class="feature">
          <h4>Presentation mode</h4>
          <p>Landscape layout with a collapsible slide rail, swipe navigation, previous and next controls, and jump-to-slide thumbnails.</p>
        </div>
        <div class="feature">
          <h4>Zoom into detail</h4>
          <p>Pinch to zoom and pan around dense charts or small print, then double-tap to return to fit-to-screen.</p>
        </div>
        <div class="feature">
          <h4>Immersive fullscreen</h4>
          <p>Hide the interface so the audience sees only the slide. Tap once to bring the controls back.</p>
        </div>
        <div class="feature">
          <h4>Resume where you stopped</h4>
          <p>Reopen a deck and DeckView returns to the last slide you were viewing, not the title slide.</p>
        </div>
        <div class="feature">
          <h4>No account, no upload</h4>
          <p>Import with Android's own file picker. Decks stay in private app storage and are never sent to a server.</p>
        </div>
      </div>
    </div>
  </section>

  <section class="section section-alt">
    <div class="container">
      <div class="dv-hero-grid" style="align-items:center;">
        <div>
          <h2>Built for the room, not the feed</h2>
          <p class="lead">When someone is watching, the interface should get out of the way. DeckView switches to a landscape presentation view and gives you four controls: slide, jump, zoom, fullscreen.</p>
          <ul>
            <li><strong>Slide:</strong> swipe left or right, or use the previous and next buttons.</li>
            <li><strong>Jump:</strong> open the slide rail and tap any thumbnail to go straight there.</li>
            <li><strong>Zoom:</strong> pinch into a table or a chart; double-tap to fit the slide again.</li>
            <li><strong>Fullscreen:</strong> hide the chrome and present the slide edge to edge.</li>
          </ul>
          <p>Everything works with the phone held in landscape, and the last slide is remembered when you come back.</p>
        </div>
        <div>
          <img src="/assets/deckview/viewer-fullscreen.webp" width="1200" height="540" alt="A full-screen slide in DeckView with no interface visible" style="width:100%;height:auto;border-radius:12px;border:1px solid #E8E8EC;" loading="lazy" decoding="async" />
          <p class="page-meta" style="text-align:right;">Fullscreen hides every control.</p>
        </div>
      </div>
    </div>
  </section>

  <section class="section">
    <div class="container">
      <div class="dv-hero-grid" style="align-items:center;">
        <div>
          <img src="/assets/deckview/library.webp" width="540" height="1200" alt="DeckView library listing six presentations with covers, slide counts, and file sizes" style="width:100%;max-width:280px;height:auto;border-radius:14px;border:1px solid #E8E8EC;box-shadow:0 12px 40px rgba(0,0,0,0.08);" loading="lazy" decoding="async" />
        </div>
        <div>
          <h2>A library that stays out of the way</h2>
          <p>Imported decks appear as cards with their cover, slide count, and file size. Search by name, sort the list, and switch between grid and list views. Recently opened decks stay at the top so the deck you need is one tap away.</p>
          <p>The library is also the only place DeckView shows an ad. Inside the viewer there are no banners, no interstitials, and no pop-ups over the slide.</p>
          <p><a href="/deckview/offline-pptx-viewer/">How offline viewing and local storage work &rarr;</a></p>
        </div>
      </div>
    </div>
  </section>

  <section class="section section-alt" id="how-to-open">
    <div class="container">
      <h2>How to open a .pptx file on Android</h2>
      <p class="lead">Four steps, about thirty seconds.</p>
      <ol class="steps">
        <li><span class="step-num">1</span><div><h4>Install DeckView</h4><p>Get it free from Google Play on Android 7.0 or newer.</p></div></li>
        <li><span class="step-num">2</span><div><h4>Tap Import and pick the file</h4><p>Choose a .pptx from Downloads, Files, Google Drive, OneDrive, Dropbox, or any provider that appears in Android's file picker.</p></div></li>
        <li><span class="step-num">3</span><div><h4>Open it from the library</h4><p>The deck is saved locally with its cover and slide count. Tap it to render the first slide.</p></div></li>
        <li><span class="step-num">4</span><div><h4>Turn the phone and present</h4><p>Rotate to landscape, open the slide rail to jump, pinch to zoom, and go fullscreen when you are ready.</p></div></li>
      </ol>
      <p style="margin-top:24px;"><a href="/deckview/open-pptx-on-android/">See all three ways to open a .pptx on Android &rarr;</a></p>
    </div>
  </section>

  <section class="section">
    <div class="container">
      <h2>Who it is for</h2>
      <p class="lead">Anyone who receives a deck and needs to read it on a phone.</p>
      <div class="features-grid">
        <div class="feature"><h4>Sales and client meetings</h4><p>Open the proposal a client just emailed, jump to pricing, and zoom into the numbers without opening a laptop.</p></div>
        <div class="feature"><h4>Students</h4><p>Read lecture slides on the bus, search the library for the right week, and resume exactly where you stopped.</p></div>
        <div class="feature"><h4>Teachers and trainers</h4><p>Carry a lesson deck in your pocket and present from a phone or tablet when the room's computer will not cooperate.</p></div>
      </div>
    </div>
  </section>

  <section class="section section-alt">
    <div class="container">
      <h2>What DeckView does not do</h2>
      <p class="lead">A viewer should be honest about its limits.</p>
      <div class="article" style="max-width:900px;">
        <ul>
          <li><strong>It does not edit or create decks.</strong> DeckView is a viewer; use PowerPoint, Google Slides, or another editor to change a file.</li>
          <li><strong>It does not convert files.</strong> It opens .pptx and does not export PDF, images, or .ppt.</li>
          <li><strong>It does not replay animations or transitions.</strong> Each slide is shown in its final layout.</li>
          <li><strong>It does not open legacy .ppt files.</strong> Save the file as .pptx first. <a href="/deckview/pptx-vs-ppt/">PPTX vs PPT explained &rarr;</a></li>
          <li><strong>It does not remove passwords.</strong> Password-protected decks need an unprotected copy from the sender.</li>
          <li><strong>It does not cast.</strong> There is no Chromecast or AirPlay button in this release.</li>
        </ul>
      </div>
    </div>
  </section>
"""

HUB_SCHEMA = [
    {
        "@context": "https://schema.org",
        "@type": "MobileApplication",
        "@id": APP_ID,
        "name": "DeckView: PPTX Slide Viewer",
        "alternateName": "DeckView",
        "url": BASE,
        "operatingSystem": "Android 7.0+",
        "applicationCategory": "ProductivityApplication",
        "applicationSubCategory": "Presentation viewer",
        "softwareVersion": "1.0.0",
        "isAccessibleForFree": True,
        "inLanguage": "en",
        "downloadUrl": PLAY,
        "installUrl": PLAY,
        "image": SITE + "/assets/deckview/icon-512.png",
        "screenshot": [
            SITE + "/assets/deckview/viewer-rail.webp",
            SITE + "/assets/deckview/viewer-fullscreen.webp",
            SITE + "/assets/deckview/viewer-zoom.webp",
            SITE + "/assets/deckview/library.webp",
        ],
        "description": "DeckView is a free Android viewer for PowerPoint .pptx files with landscape presentation mode, a slide rail, pinch-to-zoom, fullscreen, and offline rendering.",
        "featureList": [
            "Open PowerPoint .pptx files on Android",
            "Landscape presentation mode with a collapsible slide rail",
            "Swipe, previous/next, and jump-to-slide navigation",
            "Pinch-to-zoom, pan, and double-tap reset",
            "Immersive fullscreen",
            "Resume the last viewed slide",
            "Grid and list library with search and sorting",
            "Offline viewing with no account and no uploads",
        ],
        "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
        "author": ORG,
        "publisher": ORG,
        "datePublished": UPDATED,
        "dateModified": UPDATED,
    },
    ORG,
    crumb_ld([("HighSpeedStudios", "/"), ("DeckView", None)]),
    faq_ld(HUB_FAQS),
]


def build_hub():
    url = BASE
    desc = "Open and present PowerPoint .pptx files on Android with DeckView. Offline slide rendering, landscape presentation, slide rail, zoom, and no account or uploads."
    body = HUB_BODY.replace("PLAYURL", PLAY) + faq_html(HUB_FAQS) + """
  <section class="section">
    <div class="container">
      <div class="cta-panel">
        <div class="cta-copy">
          <h2>Get DeckView on Google Play</h2>
          <p>Free for Android 7.0 and newer. No account, no uploads, and no ads inside the viewer.</p>
        </div>
        <a class="btn btn-badge" target="_blank" rel="noopener noreferrer" href="%s">
          <img class="gplay-badge" src="/assets/google-play-badge.svg" alt="Get it on Google Play" width="180" height="52" />
        </a>
      </div>
      <div class="related">
        <h2>DeckView guides</h2>
        <ul>
          <li><a href="/deckview/open-pptx-on-android/">How to open a PPTX file on Android</a></li>
          <li><a href="/deckview/pptx-wont-open-android/">PPTX won't open on Android? 9 fixes</a></li>
          <li><a href="/deckview/view-powerpoint-without-office/">View PowerPoint without Microsoft Office</a></li>
          <li><a href="/deckview/present-pptx-from-phone/">Present a PowerPoint from your Android phone</a></li>
          <li><a href="/deckview/offline-pptx-viewer/">Offline PPTX viewing and privacy</a></li>
          <li><a href="/deckview/pptx-vs-ppt/">PPTX vs PPT: what's the difference?</a></li>
        </ul>
      </div>
    </div>
  </section>
""" % PLAY
    html = shell(
        "DeckView: PPTX Viewer & Slide Presenter for Android",
        desc,
        url,
        body,
        HUB_SCHEMA,
        ogtype="website",
        extra_meta='  <meta name="msvalidate.01" content="%s" />' % BING,
    )
    write("deckview/index.html", html)


# --------------------------------------------------------------------------- guides

RELATED = {
    "open-pptx-on-android": [
        ("/deckview/pptx-wont-open-android/", "PPTX won't open on Android? 9 fixes"),
        ("/deckview/view-powerpoint-without-office/", "View PowerPoint without Microsoft Office"),
        ("/deckview/pptx-vs-ppt/", "PPTX vs PPT: what's the difference?"),
    ],
    "pptx-wont-open-android": [
        ("/deckview/open-pptx-on-android/", "How to open a PPTX file on Android"),
        ("/deckview/pptx-vs-ppt/", "PPTX vs PPT: what's the difference?"),
        ("/deckview/offline-pptx-viewer/", "Offline PPTX viewing and privacy"),
    ],
    "view-powerpoint-without-office": [
        ("/deckview/open-pptx-on-android/", "How to open a PPTX file on Android"),
        ("/deckview/present-pptx-from-phone/", "Present a PowerPoint from your Android phone"),
        ("/deckview/offline-pptx-viewer/", "Offline PPTX viewing and privacy"),
    ],
    "present-pptx-from-phone": [
        ("/deckview/open-pptx-on-android/", "How to open a PPTX file on Android"),
        ("/deckview/offline-pptx-viewer/", "Offline PPTX viewing and privacy"),
        ("/deckview/pptx-wont-open-android/", "PPTX won't open on Android? 9 fixes"),
    ],
    "offline-pptx-viewer": [
        ("/deckview/open-pptx-on-android/", "How to open a PPTX file on Android"),
        ("/deckview/view-powerpoint-without-office/", "View PowerPoint without Microsoft Office"),
        ("/deckview/present-pptx-from-phone/", "Present a PowerPoint from your Android phone"),
    ],
    "pptx-vs-ppt": [
        ("/deckview/open-pptx-on-android/", "How to open a PPTX file on Android"),
        ("/deckview/pptx-wont-open-android/", "PPTX won't open on Android? 9 fixes"),
        ("/deckview/view-powerpoint-without-office/", "View PowerPoint without Microsoft Office"),
    ],
}


def build_guide(g):
    slug = g["slug"]
    url = BASE + slug + "/"
    crumb_items = [("HighSpeedStudios", "/"), ("DeckView", "/deckview/"), (g["h1"], None)]
    toc = ""
    if g.get("toc"):
        toc = '<div class="toc"><p>On this page</p><ol>' + "".join(
            '<li><a href="#%s">%s</a></li>' % (i, escape(t)) for i, t in g["toc"]
        ) + "</ol></div>"

    body = crumbs(crumb_items) + """
  <section class="page-head">
    <div class="container">
      <h1>%s</h1>
      <p class="standfirst">%s</p>
      <p class="page-meta">By the HighSpeedStudios team, the developers of DeckView &middot; Updated <time datetime="%s">%s</time> &middot; <a href="/deckview/">About DeckView</a></p>
      <div class="article">
        <div class="answer"><p>%s</p></div>
      </div>
    </div>
  </section>
  <section class="section">
    <div class="container">
      <div class="article">
        %s
        %s
        <div class="cta-panel">
          <div class="cta-copy">
            <h2>Try DeckView on your next deck</h2>
            <p>Free on Google Play for Android 7.0+. Open .pptx files offline, present in landscape, and zoom into any slide. No account required.</p>
          </div>
          <a class="btn btn-badge" target="_blank" rel="noopener noreferrer" href="%s">
            <img class="gplay-badge" src="/assets/google-play-badge.svg" alt="Get it on Google Play" width="180" height="52" />
          </a>
        </div>
        <div class="related">
          <h2>Related guides</h2>
          <ul>%s</ul>
        </div>
      </div>
    </div>
  </section>
""" % (
        escape(g["h1"]),
        g["standfirst"],
        UPDATED,
        UPDATED_HUMAN,
        g["answer"],
        toc,
        g["body"],
        PLAY,
        "".join('<li><a href="%s">%s</a></li>' % (h, escape(t)) for h, t in RELATED[slug]),
    )

    article = {
        "@context": "https://schema.org",
        "@type": "Article",
        "@id": url + "#article",
        "headline": g["h1"],
        "description": g["desc"],
        "url": url,
        "mainEntityOfPage": {"@type": "WebPage", "@id": url},
        "datePublished": UPDATED,
        "dateModified": UPDATED,
        "inLanguage": "en",
        "author": ORG,
        "publisher": ORG,
        "about": {"@id": APP_ID},
        "isPartOf": {"@type": "WebSite", "name": "HighSpeedStudios", "url": SITE + "/"},
        "image": [SITE + "/assets/deckview/og.png"],
    }
    schema = [article, crumb_ld(crumb_items), faq_ld(g["faqs"])]
    html = shell(g["title"], g["desc"], url, body + faq_html(g["faqs"]), schema, ogtype="article")
    write("deckview/%s/index.html" % slug, html)


if __name__ == "__main__":
    build_hub()
    for g in GUIDES:
        build_guide(g)
    print("done")
