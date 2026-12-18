# Builds the CustomTunnel VPN app hub and problem-guide pages.
# Run from the repo root:  python tools/build_customtunnel.py
import json
import os
import re
from html import escape

from customtunnel_guides import GUIDES

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://highspeedstudios.space"
BASE = SITE + "/customtunnel/"
PLAY = "https://play.google.com/store/apps/details?id=com.customtunnel.aiotunnelvpn"
DEV_PAGE = "https://play.google.com/store/apps/developer?id=HighSpeedStudios"
PRIVACY = "/privacy-policy.html"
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
  <meta name="theme-color" content="#111111" />
{extra_meta}
  <meta property="og:type" content="{ogtype}" />
  <meta property="og:site_name" content="HighSpeedStudios" />
  <meta property="og:title" content="{title}" />
  <meta property="og:description" content="{desc}" />
  <meta property="og:url" content="{url}" />
  <meta property="og:image" content="{site}/assets/customtunnel/og.png" />
  <meta property="og:image:width" content="1200" />
  <meta property="og:image:height" content="630" />
  <meta property="og:image:alt" content="CustomTunnel VPN - 9-protocol VPN client for Android" />
  <meta name="twitter:card" content="summary_large_image" />
  <meta name="twitter:title" content="{title}" />
  <meta name="twitter:description" content="{desc}" />
  <meta name="twitter:image" content="{site}/assets/customtunnel/og.png" />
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
            <a href="/customtunnel/" role="menuitem" aria-current="page"><img src="/assets/customtunnel/icon-192.png" alt="" class="dd-icon" /> CustomTunnel VPN</a>
            <a href="/pdfiles-merger.html" role="menuitem"><img src="/assets/pdfiles_merger.png" alt="" class="dd-icon" /> PDFiles Merger</a>
            <a href="/onething-quran.html" role="menuitem"><img src="/assets/onething_quran.png" alt="" class="dd-icon" /> OneThing Quran</a>
            <a href="/deckview/" role="menuitem"><img src="/assets/deckview/icon-192.png" alt="" class="dd-icon" /> DeckView - PPTX Viewer</a>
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
          <a href="mailto:moodesigner.99@gmail.com">Contact</a>
          <a target="_blank" rel="noopener noreferrer" href="{dev_page}">Google Play</a>
        </div>
      </div>
      <p class="copy">&copy; 2026 HighSpeedStudios. All rights reserved. &bull; <a href="/app-ads.txt">app-ads.txt</a> &bull; CustomTunnel VPN package: com.customtunnel.aiotunnelvpn</p>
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
    footer = FOOTER.replace("{dev_page}", DEV_PAGE)
    scripts = "\n".join(ld(s) for s in schema)
    footer = footer.replace("</body>", scripts + "\n</body>")
    if not url.rstrip("/").endswith("/customtunnel"):
        header = header.replace(' aria-current="page"', "")
    return head + header + "\n" + body + "\n" + footer


def write(rel, html):
    path = os.path.join(ROOT, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote", rel, len(html), "bytes")


# --------------------------------------------------------------------------- hub

HUB_FAQS = [
    ("What is CustomTunnel VPN?",
     "CustomTunnel VPN (formerly Custom HTTP) is a free Android VPN and tunnel client for your own server, provider configuration, or subscription. It supports 9 protocols and creates a real Android VPN connection with full-device TUN routing."),
    ("Which protocols does CustomTunnel VPN support?",
     "SSH, VMess, VLESS, VLESS + REALITY, Trojan, Shadowsocks, WireGuard, Hysteria 2, and SlowDNS. OpenVPN and Psiphon are not supported."),
    ("Is CustomTunnel VPN free?",
     "Yes. Basic tunneling is free and supported by ads. An optional 6-hour Pro Pass, unlocked by watching a short rewarded video, adds per-app split tunneling, Gaming Mode (UDPGW), Ping all nodes, and password-encrypted export."),
    ("Does CustomTunnel VPN provide VPN servers?",
     "No. It is a bring-your-own-server client. You add your own server, provider node, or subscription. The app does not operate VPN servers."),
    ("Does CustomTunnel VPN keep logs or browsing history?",
     "The app does not collect browsing history or require an account. Saved configurations are encrypted on the device. Your traffic goes through the server you choose, so privacy beyond the app depends on that server and provider."),
    ("Do I need root on Android?",
     "No. CustomTunnel VPN uses Android's VpnService to create a system VPN interface. It requires Android 7.0 (API 24) or newer."),
    ("How do I add a node?",
     "Open Nodes and use Import from URI, Scan QR code, or Add node. You can paste vless://, vmess://, trojan://, ss://, hysteria2://, and wg:// links, a subscription URL, or a full WireGuard config."),
    ("Does it work with a proxy only, or a real VPN?",
     "It creates a real Android VPN interface with full-device TUN routing through the bundled Xray core, Hysteria 2, WireGuard, or the SSH/dnstt engines. Apps do not need their own proxy settings."),
    ("Are ads shown during a connection?",
     "Ads never block or delay Disconnect and never appear in Logs or Config. There is an App Open ad, native and banner placements, and interstitials after connecting or disconnecting. The Pro Pass does not turn ads off."),
    ("Does CustomTunnel VPN start automatically on boot?",
     "No. Android does not allow a VPN to start in the background without opening the app. CustomTunnel VPN can connect when opened on Wi-Fi if you enable that setting, and it has a Quick Settings tile for one-tap access."),
]

HUB_BODY = """
  <section class="ct-hero">
    <div class="container ct-hero-grid">
      <div>
        <div class="ct-kicker"><img src="/assets/customtunnel/icon-192.png" alt="" width="34" height="34" /> HighSpeedStudios &middot; Free with ads &middot; Android 7.0+</div>
        <h1>One VPN client for Android. Nine protocols. Your server.</h1>
        <p>CustomTunnel VPN (formerly Custom HTTP) turns your own server, provider configuration, or subscription into a real Android VPN. SSH, VLESS, REALITY, WireGuard, Hysteria 2, SlowDNS and more, in one completely redesigned app.</p>
        <div class="cta-row">
          <a class="btn btn-badge" target="_blank" rel="noopener noreferrer" href="PLAYURL">
            <img class="gplay-badge" src="/assets/google-play-badge.svg" alt="Get CustomTunnel VPN on Google Play" width="180" height="52" />
          </a>
          <a class="btn btn-light" href="#protocols">See all 9 protocols</a>
        </div>
        <p class="ct-hero-meta">No account &middot; No browsing history &middot; Package com.customtunnel.aiotunnelvpn</p>
      </div>
      <div class="ct-hero-visual">
        <img src="/assets/customtunnel/home.webp" width="540" height="1200" alt="CustomTunnel VPN Home screen with a redesigned black and mint interface, status diamond, live upload and download statistics, and Connect button" fetchpriority="high" decoding="async" />
        <p class="ct-hero-caption">The redesigned Home screen</p>
      </div>
    </div>
  </section>

  <section class="section" style="padding: 28px 0 0;">
    <div class="container">
      <div class="article">
        <div class="answer"><p>CustomTunnel VPN (formerly Custom HTTP) is a free Android VPN and tunnel client for your own server, provider node, or subscription. It supports 9 protocols &mdash; SSH, VMess, VLESS, VLESS + REALITY, Trojan, Shadowsocks, WireGuard, Hysteria 2, and SlowDNS &mdash; and routes traffic through Android's VpnService with full-device TUN routing. No account or root is required.</p></div>
      </div>
    </div>
  </section>

  <section class="section">
    <div class="container">
      <h2>What CustomTunnel VPN does</h2>
      <p class="lead">Bring your own server and keep control of where your traffic goes. CustomTunnel VPN handles the tunnel, the Android VPN interface, and the routing.</p>
      <div class="features-grid">
        <div class="feature">
          <h4>9 protocols in one app</h4>
          <p>SSH, VMess, VLESS, VLESS + REALITY, Trojan, Shadowsocks, WireGuard, Hysteria 2, and SlowDNS share one node list and one interface.</p>
        </div>
        <div class="feature">
          <h4>Real Android VPN</h4>
          <p>Uses VpnService with full-device TUN routing through bundled Xray, Hysteria 2, WireGuard, and dnstt engines. Not a browser-only proxy.</p>
        </div>
        <div class="feature">
          <h4>Completely redesigned</h4>
          <p>Pure black, mint accents, sharp corners, and Space Grotesk. A faster, cleaner layout built around four simple tabs.</p>
        </div>
        <div class="feature">
          <h4>Import in seconds</h4>
          <p>Paste a share link, scan a QR code, add a subscription URL, or import a full WireGuard config. Existing profiles migrate automatically.</p>
        </div>
        <div class="feature">
          <h4>Precise controls</h4>
          <p>Kill switch, auto-reconnect, DNS presets and DoH, IPv6 leak blocking, LAN bypass, MTU, per-node transport and SSH payload options.</p>
        </div>
        <div class="feature">
          <h4>Free with optional Pro tools</h4>
          <p>Basic tunneling is free with ads. A 6-hour Pro Pass unlocks split tunneling, Gaming Mode, Ping all nodes, and encrypted export.</p>
        </div>
      </div>
    </div>
  </section>

  <section class="section section-alt" id="protocols">
    <div class="container">
      <h2>All 9 protocols</h2>
      <p class="lead">Use the protocol your server or provider supports. Each node keeps its own transport, DNS, and routing settings.</p>
      <div class="features-grid">
        <div class="feature"><h4>SSH</h4><p>TCP tunnel over a standard SSH login with password or private key. Payload and SNI options for restrictive networks; UDPGW adds UDP.</p></div>
        <div class="feature"><h4>VMess</h4><p>The original V2Ray protocol with built-in encryption and broad panel compatibility. Best for older servers and VMess-only subscriptions.</p></div>
        <div class="feature"><h4>VLESS</h4><p>Lightweight Xray protocol with low overhead. Use it with TLS or pair it with REALITY for a modern, fast connection.</p></div>
        <div class="feature"><h4>VLESS + REALITY</h4><p>Borrows a real TLS handshake from a destination site. No certificate needed on the server and harder to fingerprint than plain TLS.</p></div>
        <div class="feature"><h4>Trojan</h4><p>Looks like ordinary HTTPS traffic and connects with a password. A good fit when TLS on port 443 is the only path out.</p></div>
        <div class="feature"><h4>Shadowsocks</h4><p>Lightweight encrypted proxy protocol with multiple ciphers. Fast to set up and widely offered by providers.</p></div>
        <div class="feature"><h4>WireGuard</h4><p>Modern UDP VPN with a fast handshake and low battery use. Import wg:// links, wireguard:// links, or full .conf files.</p></div>
        <div class="feature"><h4>Hysteria 2</h4><p>QUIC-based tunnel built for lossy and high-latency mobile networks, with optional certificate pinning for self-signed servers.</p></div>
        <div class="feature"><h4>SlowDNS</h4><p>DNS tunneling through the bundled dnstt library, for networks that allow only DNS. Slow by design, useful when nothing else gets through.</p></div>
      </div>
      <p style="margin-top:24px;"><a href="/customtunnel/vless-vs-vmess/">VLESS vs VMess compared &rarr;</a> &middot; <a href="/customtunnel/wireguard-vs-openvpn-android/">WireGuard vs OpenVPN &rarr;</a> &middot; <a href="/customtunnel/slowdns-dnstt-android/">How SlowDNS works &rarr;</a></p>
    </div>
  </section>

  <section class="section">
    <div class="container">
      <div class="ct-hero-grid" style="align-items:center;">
        <div>
          <h2>Real VPN tunneling, not just a proxy</h2>
          <p class="lead">CustomTunnel VPN creates a system VPN interface with Android VpnService and routes traffic through the tunnel you choose.</p>
          <ul>
            <li><strong>Full-device TUN routing:</strong> ordinary apps use the tunnel without per-app proxy settings.</li>
            <li><strong>Per-app split tunneling (Pro Pass):</strong> choose exactly which apps use the VPN and which go direct.</li>
            <li><strong>Kill switch and auto-reconnect:</strong> hold traffic while retrying so nothing leaks during a drop.</li>
            <li><strong>Leak protection:</strong> IPv6 is captured and blocked by default, LAN traffic can bypass the tunnel, and DNS can be set per app or via DoH.</li>
            <li><strong>No root required:</strong> works on stock Android 7.0 and newer.</li>
          </ul>
          <p><a href="/customtunnel/split-tunneling-android/">How split tunneling works on Android &rarr;</a></p>
        </div>
        <div>
          <img src="/assets/customtunnel/config.webp" width="540" height="1200" alt="CustomTunnel VPN Config screen showing MTU, auto-reconnect, kill switch, IPv6 blocking, LAN bypass, app lock PIN, and DNS presets" style="width:100%;max-width:280px;height:auto;display:block;margin:0 auto;border-radius:14px;border:1px solid #E4E4E0;box-shadow:0 12px 40px rgba(0,0,0,0.10);" loading="lazy" decoding="async" />
        </div>
      </div>
    </div>
  </section>

  <section class="section section-alt">
    <div class="container">
      <h2>A faster, cleaner interface</h2>
      <p class="lead">The 2.0 release rebuilds the app from the ground up with a pure black canvas, mint accents, sharp corners, and one clear action on every screen.</p>
      <div class="shot-grid ct-shots">
        <figure>
          <img src="/assets/customtunnel/onboarding-protocols.webp" width="540" height="1200" alt="Onboarding screen listing all supported protocols and the verified engine" loading="lazy" decoding="async" />
          <figcaption>One verified engine for every protocol.</figcaption>
        </figure>
        <figure>
          <img src="/assets/customtunnel/nodes.webp" width="540" height="1200" alt="Nodes screen with Add node, Import from URI, Scan QR code, and Ping all nodes controls" loading="lazy" decoding="async" />
          <figcaption>Nodes, imports, and ping in one list.</figcaption>
        </figure>
        <figure>
          <img src="/assets/customtunnel/onboarding-gaming.webp" width="540" height="1200" alt="Onboarding screen explaining per-node routing, split tunneling, and UDPGW for games" loading="lazy" decoding="async" />
          <figcaption>Per-node routing and UDPGW for games.</figcaption>
        </figure>
      </div>
      <ul>
        <li><strong>Four tabs:</strong> Home, Nodes, Logs, and Config. No hidden menus.</li>
        <li><strong>Live status:</strong> upload and download counters, session timer, active node, and a one-tap Connect button.</li>
        <li><strong>Per-node logs:</strong> see the handshake and every step of a connection in plain language.</li>
        <li><strong>Ads kept out of the way:</strong> banners and native cards never cover controls, and there are no ads in Logs or Config.</li>
      </ul>
    </div>
  </section>

  <section class="section">
    <div class="container">
      <h2>Built for control</h2>
      <p class="lead">Everything you need to manage connections across networks, with the power tools clearly marked.</p>
      <div class="features-grid">
        <div class="feature"><h4>Nodes and pings</h4><p>Add, edit, and switch nodes. Ping any node individually, or test all at once with Ping all nodes (Pro Pass). Find fastest server connects the quickest node in one tap.</p></div>
        <div class="feature"><h4>Gaming Mode (Pro Pass)</h4><p>UDP gateway support carries UDP for games and voice calls over SSH and SlowDNS, with a wake lock to keep the connection alive.</p></div>
        <div class="feature"><h4>Per-app split tunneling (Pro Pass)</h4><p>Include only selected apps or exclude a few. Each node keeps its own list.</p></div>
        <div class="feature"><h4>Encrypted export (Pro Pass)</h4><p>Save a password-encrypted backup of profiles and settings and restore it on another device. Plain export is available for free.</p></div>
        <div class="feature"><h4>Custom payloads</h4><p>SNI / payload host, HTTP payload, custom headers, and auto-replacements for SSH and HTTP transports.</p></div>
        <div class="feature"><h4>DNS and routing</h4><p>System, Cloudflare, Google, Quad9, or AdGuard DNS, custom servers, DNS over HTTPS, IPv6 leak blocking, LAN bypass, and configurable MTU.</p></div>
        <div class="feature"><h4>App lock</h4><p>Optional PIN gate for the whole app with optional biometrics. PINs are stored as a salted PBKDF2 hash, never plain text.</p></div>
        <div class="feature"><h4>Encrypted storage</h4><p>Saved node details are encrypted on the device. No account is required to use the app.</p></div>
        <div class="feature"><h4>Quick Settings tile</h4><p>Connect or disconnect from Android Quick Settings without opening the app.</p></div>
      </div>
    </div>
  </section>

  <section class="section section-alt">
    <div class="container">
      <div class="ct-hero-grid" style="align-items:center;">
        <div>
          <img src="/assets/customtunnel/onboarding-import.webp" width="540" height="1200" alt="Onboarding screen showing import support for vless, vmess, trojan, ss, hysteria2, wg links, QR codes, and subscription lists" style="width:100%;max-width:280px;height:auto;display:block;border-radius:14px;border:1px solid #E4E4E0;box-shadow:0 12px 40px rgba(0,0,0,0.10);" loading="lazy" decoding="async" />
        </div>
        <div>
          <h2>Import your way</h2>
          <p class="lead">Paste a share link, scan a QR code, or add a subscription URL. The app parses the fields for you.</p>
          <div class="table-wrap">
            <table class="cmp">
              <thead><tr><th>Method</th><th>Formats</th></tr></thead>
              <tbody>
                <tr><td>Share link</td><td><code>vless://</code>, <code>vmess://</code>, <code>trojan://</code>, <code>ss://</code>, <code>hysteria2://</code>, <code>wg://</code>, <code>wireguard://</code></td></tr>
                <tr><td>QR code</td><td>Scan a share link from a panel or another device</td></tr>
                <tr><td>Subscription</td><td>An http(s) URL returning a base64 list of share links</td></tr>
                <tr><td>WireGuard config</td><td>A full <code>.conf</code> block</td></tr>
                <tr><td>Backup</td><td>CustomTunnel v2 export file, plain or password-encrypted</td></tr>
                <tr><td>Previous app</td><td>Profiles from the old Flutter app migrate automatically on first launch</td></tr>
              </tbody>
            </table>
          </div>
          <p><a href="/customtunnel/v2ray-client-android/">Full V2Ray/Xray client setup guide &rarr;</a></p>
        </div>
      </div>
    </div>
  </section>

  <section class="section">
    <div class="container">
      <div class="article">
        <h2>Privacy and security</h2>
        <ul>
          <li><strong>Encrypted configurations:</strong> node details are stored encrypted on your device.</li>
          <li><strong>App lock:</strong> optional PIN with optional biometrics; PINs use salted PBKDF2, not plain text.</li>
          <li><strong>No account:</strong> nothing to register. There is no sign-in and no HighSpeedStudios account.</li>
          <li><strong>No browsing history:</strong> the app does not keep a browsing history or sell personal data.</li>
          <li><strong>No servers from us:</strong> CustomTunnel VPN does not operate the servers you connect to.</li>
          <li><strong>Ads:</strong> served by Google AdMob, with a consent form where required by regulation (for example EEA and UK users).</li>
        </ul>
        <p>Your traffic is sent through the server, provider, and protocol you choose. Privacy beyond the app depends on that infrastructure and on the protocol. Use servers you trust and are authorized to use.</p>
      </div>
    </div>
  </section>

  <section class="section section-alt">
    <div class="container">
      <div class="article">
        <h2>Free with an optional Pro Pass</h2>
        <p>Basic tunneling is free and supported by ads. There is no subscription and no paid tier.</p>
        <p>Watch an optional short rewarded video to unlock the <strong>6-hour Pro Pass</strong>:</p>
        <ul>
          <li>Per-app split tunneling</li>
          <li>Gaming Mode (UDP gateway + wake lock)</li>
          <li>Ping all nodes</li>
          <li>Password-encrypted export</li>
        </ul>
        <p>The pass stacks if you watch another video and survives a reboot. It does not remove ads: App Open, banner, native, and post-connect / post-disconnect interstitials stay live. Ads never appear before you connect, never block or delay Disconnect, and never appear in Logs or Config.</p>
      </div>
    </div>
  </section>

  <section class="section" id="how-to-connect">
    <div class="container">
      <h2>How to connect</h2>
      <p class="lead">Four steps, about a minute.</p>
      <ol class="steps">
        <li><span class="step-num">1</span><div><h4>Install and open CustomTunnel VPN</h4><p>Get it free from Google Play on Android 7.0 or newer. No account and no root.</p></div></li>
        <li><span class="step-num">2</span><div><h4>Add or import a node</h4><p>Use Import from URI, Scan QR code, Add node, or add a subscription URL. Check that the protocol was detected correctly.</p></div></li>
        <li><span class="step-num">3</span><div><h4>Choose routing</h4><p>Send all apps through the tunnel, or configure a split-tunnel list (Pro Pass). Set DNS, kill switch, and MTU in Config if needed.</p></div></li>
        <li><span class="step-num">4</span><div><h4>Tap Connect and approve the VPN prompt</h4><p>Android asks once for VPN permission. The Home screen shows the tunnel state, live traffic, and a session timer. Disconnect from Home, the notification, or the Quick Settings tile.</p></div></li>
      </ol>
    </div>
  </section>

  <section class="section section-alt">
    <div class="container">
      <h2>Who it is for</h2>
      <p class="lead">People who already have a server or a provider and want one clean client for all of it.</p>
      <div class="features-grid">
        <div class="feature"><h4>Self-hosters</h4><p>Run Xray, WireGuard, SSH, or Hysteria 2 on your own VPS and manage every node in one Android app.</p></div>
        <div class="feature"><h4>Provider customers</h4><p>Import a subscription or QR code, switch nodes, and keep your banking apps off the tunnel with split tunneling.</p></div>
        <div class="feature"><h4>Restricted networks</h4><p>Use TCP/TLS or REALITY when UDP is blocked, and SlowDNS when only DNS gets through.</p></div>
      </div>
    </div>
  </section>

  <section class="section">
    <div class="container">
      <div class="article">
        <h2>What CustomTunnel VPN does not do</h2>
        <p>An honest client is clear about its limits.</p>
        <ul>
          <li><strong>It does not provide VPN servers.</strong> You need your own server, provider node, or subscription.</li>
          <li><strong>It does not support OpenVPN or Psiphon.</strong> The nine supported protocols are listed above.</li>
          <li><strong>It does not auto-start on boot or on a schedule.</strong> Android does not allow a VPN to start in the background without opening the app. There is an option to connect when opening on Wi-Fi and a Quick Settings tile.</li>
          <li><strong>It does not have a home-screen widget or per-app usage statistics.</strong></li>
          <li><strong>It does not use DNS over TLS.</strong> The bundled Xray core supports plain DNS and DNS over HTTPS; the DoT setting is saved but not used for connections.</li>
          <li><strong>It does not make ads disappear with the Pro Pass.</strong> Basic use stays free with ads.</li>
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
        "name": "CustomTunnel VPN",
        "alternateName": ["Custom Tunnel", "Custom HTTP"],
        "url": BASE,
        "operatingSystem": "Android 7.0+",
        "applicationCategory": "UtilitiesApplication",
        "applicationSubCategory": "VPN and tunnel client",
        "softwareVersion": "2.0.0",
        "isAccessibleForFree": True,
        "inLanguage": "en",
        "downloadUrl": PLAY,
        "installUrl": PLAY,
        "image": SITE + "/assets/customtunnel/icon-512.png",
        "screenshot": [
            SITE + "/assets/customtunnel/home.webp",
            SITE + "/assets/customtunnel/nodes.webp",
            SITE + "/assets/customtunnel/config.webp",
            SITE + "/assets/customtunnel/onboarding-protocols.webp",
        ],
        "description": "CustomTunnel VPN is a free, bring-your-own-server VPN and tunnel client for Android with 9 protocols: SSH, VMess, VLESS, VLESS + REALITY, Trojan, Shadowsocks, WireGuard, Hysteria 2, and SlowDNS. It uses Android VpnService for full-device TUN routing and supports split tunneling, QR and subscription import, kill switch, DNS over HTTPS, and a redesigned black and mint interface.",
        "featureList": [
            "9 protocols: SSH, VMess, VLESS, VLESS + REALITY, Trojan, Shadowsocks, WireGuard, Hysteria 2, SlowDNS",
            "Real Android VPN with VpnService and full-device TUN routing",
            "Per-app split tunneling (Pro Pass)",
            "Gaming Mode with UDP gateway (Pro Pass)",
            "Ping all nodes (Pro Pass) and Find fastest server",
            "Password-encrypted export and import (Pro Pass)",
            "Import by share link, QR code, subscription URL, or WireGuard config",
            "Kill switch, auto-reconnect, IPv6 leak blocking, and LAN bypass",
            "DNS presets, custom DNS, and DNS over HTTPS",
            "Encrypted local configuration storage and optional app lock",
            "Quick Settings tile for connect and disconnect",
            "No account, no root, no browsing history",
        ],
        "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
        "author": ORG,
        "publisher": ORG,
        "datePublished": UPDATED,
        "dateModified": UPDATED,
    },
    ORG,
    crumb_ld([("HighSpeedStudios", "/"), ("CustomTunnel VPN", None)]),
    faq_ld(HUB_FAQS),
]


def build_hub():
    url = BASE
    desc = "CustomTunnel VPN is a free, bring-your-own-server VPN client for Android with 9 protocols, split tunneling, QR import, and no account required."
    body = HUB_BODY.replace("PLAYURL", PLAY) + faq_html(HUB_FAQS) + """
  <section class="section">
    <div class="container">
      <div class="cta-panel">
        <div class="cta-copy">
          <h2>Get CustomTunnel VPN on Google Play</h2>
          <p>Free for Android 7.0 and newer. Bring your own server or subscription. No account, no root, no browsing history.</p>
        </div>
        <a class="btn btn-badge" target="_blank" rel="noopener noreferrer" href="%s">
          <img class="gplay-badge" src="/assets/google-play-badge.svg" alt="Get it on Google Play" width="180" height="52" />
        </a>
      </div>
      <div class="related">
        <h2>CustomTunnel VPN guides</h2>
        <ul>
          <li><a href="/customtunnel/ssh-tunnel-android/">How to create an SSH tunnel on Android</a></li>
          <li><a href="/customtunnel/vless-vs-vmess/">VLESS vs VMess: which should you use?</a></li>
          <li><a href="/customtunnel/v2ray-client-android/">V2Ray and Xray client for Android: setup guide</a></li>
          <li><a href="/customtunnel/wireguard-vs-openvpn-android/">WireGuard vs OpenVPN on Android</a></li>
          <li><a href="/customtunnel/split-tunneling-android/">Split tunneling on Android: per-app VPN</a></li>
          <li><a href="/customtunnel/vpn-not-connecting-android/">VPN not connecting on Android? 10 fixes</a></li>
          <li><a href="/customtunnel/slowdns-dnstt-android/">SlowDNS on Android: DNS tunneling with dnstt</a></li>
        </ul>
      </div>
    </div>
  </section>
""" % PLAY
    html = shell(
        "CustomTunnel VPN: 9-Protocol VPN Client for Android",
        desc,
        url,
        body,
        HUB_SCHEMA,
        ogtype="website",
        extra_meta='  <meta name="msvalidate.01" content="%s" />' % BING,
    )
    write("customtunnel/index.html", html)


# --------------------------------------------------------------------------- guides

RELATED = {
    "ssh-tunnel-android": [
        ("/customtunnel/split-tunneling-android/", "Split tunneling on Android: per-app VPN"),
        ("/customtunnel/slowdns-dnstt-android/", "SlowDNS on Android: DNS tunneling with dnstt"),
        ("/customtunnel/vpn-not-connecting-android/", "VPN not connecting on Android? 10 fixes"),
    ],
    "vless-vs-vmess": [
        ("/customtunnel/v2ray-client-android/", "V2Ray and Xray client for Android: setup guide"),
        ("/customtunnel/ssh-tunnel-android/", "How to create an SSH tunnel on Android"),
        ("/customtunnel/vpn-not-connecting-android/", "VPN not connecting on Android? 10 fixes"),
    ],
    "v2ray-client-android": [
        ("/customtunnel/vless-vs-vmess/", "VLESS vs VMess: which should you use?"),
        ("/customtunnel/split-tunneling-android/", "Split tunneling on Android: per-app VPN"),
        ("/customtunnel/vpn-not-connecting-android/", "VPN not connecting on Android? 10 fixes"),
    ],
    "wireguard-vs-openvpn-android": [
        ("/customtunnel/v2ray-client-android/", "V2Ray and Xray client for Android: setup guide"),
        ("/customtunnel/vpn-not-connecting-android/", "VPN not connecting on Android? 10 fixes"),
        ("/customtunnel/split-tunneling-android/", "Split tunneling on Android: per-app VPN"),
    ],
    "split-tunneling-android": [
        ("/customtunnel/ssh-tunnel-android/", "How to create an SSH tunnel on Android"),
        ("/customtunnel/v2ray-client-android/", "V2Ray and Xray client for Android: setup guide"),
        ("/customtunnel/vpn-not-connecting-android/", "VPN not connecting on Android? 10 fixes"),
    ],
    "vpn-not-connecting-android": [
        ("/customtunnel/ssh-tunnel-android/", "How to create an SSH tunnel on Android"),
        ("/customtunnel/v2ray-client-android/", "V2Ray and Xray client for Android: setup guide"),
        ("/customtunnel/slowdns-dnstt-android/", "SlowDNS on Android: DNS tunneling with dnstt"),
    ],
    "slowdns-dnstt-android": [
        ("/customtunnel/ssh-tunnel-android/", "How to create an SSH tunnel on Android"),
        ("/customtunnel/vpn-not-connecting-android/", "VPN not connecting on Android? 10 fixes"),
        ("/customtunnel/split-tunneling-android/", "Split tunneling on Android: per-app VPN"),
    ],
}


def build_guide(g):
    slug = g["slug"]
    url = BASE + slug + "/"
    crumb_items = [("HighSpeedStudios", "/"), ("CustomTunnel VPN", "/customtunnel/"), (g["h1"], None)]
    toc = ""
    if g.get("toc"):
        toc = '<div class="toc"><p>On this page</p><ol>' + "".join(
            '<li><a href="#%s">%s</a></li>' % (i, escape(re.sub(r"^\d+\.\s*", "", t))) for i, t in g["toc"]
        ) + "</ol></div>"

    body = crumbs(crumb_items) + """
  <section class="page-head">
    <div class="container">
      <h1>%s</h1>
      <p class="standfirst">%s</p>
      <p class="page-meta">By the HighSpeedStudios team, the developers of CustomTunnel VPN &middot; Updated <time datetime="%s">%s</time> &middot; <a href="/customtunnel/">About CustomTunnel VPN</a></p>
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
            <h2>Try CustomTunnel VPN on Android</h2>
            <p>Free on Google Play for Android 7.0+. Bring your own server or subscription, import a node, and connect. No account required.</p>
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
        "image": [SITE + "/assets/customtunnel/og.png"],
    }
    schema = [article, crumb_ld(crumb_items), faq_ld(g["faqs"])]
    html = shell(g["title"], g["desc"], url, body + faq_html(g["faqs"]), schema, ogtype="article")
    write("customtunnel/%s/index.html" % slug, html)


if __name__ == "__main__":
    build_hub()
    for g in GUIDES:
        build_guide(g)
    print("done")
