# Content for the CustomTunnel VPN problem-guide pages.
# Each entry becomes /customtunnel/<slug>/ with Article + BreadcrumbList + FAQPage markup.

GUIDES = [
    # ------------------------------------------------------------------ 1
    {
        "slug": "ssh-tunnel-android",
        "title": "How to Create an SSH Tunnel on Android Without Root",
        "desc": "Create an SSH tunnel on Android without root. Add your SSH server, pick a protocol, route all apps or only some, and connect through a real VPN interface.",
        "h1": "How to create an SSH tunnel on Android",
        "standfirst": "An SSH tunnel turns a normal SSH login into a private route for your phone's traffic. You do not need root, and you do not need a special VPN server; an SSH account you already control is enough.",
        "answer": "Install an SSH tunnel client such as CustomTunnel VPN, add your server's host, port, username, and password or private key, choose SSH, then tap Connect and approve Android's VPN prompt. No root is required.",
        "toc": [
            ("what-is", "What an SSH tunnel does"),
            ("what-you-need", "What you need"),
            ("steps", "Step by step"),
            ("udp", "UDP, games, and voice calls"),
            ("ssh-vs-slowdns", "SSH vs SlowDNS"),
            ("split", "Route only some apps"),
            ("problems", "Common problems"),
            ("faq", "Frequently asked questions"),
        ],
        "body": """
<h2 id="what-is">What an SSH tunnel does</h2>
<p>SSH (Secure Shell) is the protocol most servers use for encrypted remote login. A tunnel client reuses that login to carry other traffic. On Android, an SSH tunnel app asks the system to create a VPN interface through <code>VpnService</code> and forwards the device's TCP connections through the SSH server using port forwarding.</p>
<p>The result is a full-device tunnel, not just a proxy inside one browser. Apps send traffic to the phone's VPN interface; the client forwards it over SSH; the server makes the outbound connection on your behalf.</p>
<p>One limit matters from the start: SSH carries TCP, not UDP. Game traffic, voice calls, and some video apps use UDP, which needs an extra UDP gateway (explained below).</p>

<h2 id="what-you-need">What you need before you start</h2>
<ul>
  <li><strong>An SSH server you are allowed to use</strong> — a VPS, a home server running OpenSSH, or an SSH account from a provider.</li>
  <li><strong>The server address and port.</strong> The default is 22; many providers use a custom port such as 443 or 2222.</li>
  <li><strong>A username</strong> and either a <strong>password</strong> or a <strong>private key</strong>.</li>
  <li><strong>Android 7.0 or newer</strong> and CustomTunnel VPN from Google Play.</li>
  <li><strong>No root.</strong> Android's own VPN service handles routing.</li>
</ul>
<div class="callout">
  <p><strong>Server checklist:</strong> TCP forwarding must be allowed on the server (<code>AllowTcpForwarding yes</code> in <code>sshd_config</code>, which is the OpenSSH default). If you use a provider's SSH account, this is normally already configured.</p>
</div>

<h2 id="steps">Step by step: create the tunnel on Android</h2>
<ol>
  <li><strong>Install CustomTunnel VPN</strong> from Google Play and open it.</li>
  <li><strong>Go to Nodes</strong> and tap <strong>Add node</strong>.</li>
  <li><strong>Choose SSH</strong> as the protocol.</li>
  <li><strong>Enter the details:</strong> a profile name you will recognize, the server host or IP, the port, the username, and the password or private key.</li>
  <li><strong>Optional:</strong> set a custom payload or SNI host, DNS, or an HTTP payload if your server or network needs one.</li>
  <li><strong>Tap Save profile</strong>, then select the node on the Home screen.</li>
  <li><strong>Tap Connect</strong> and approve Android's VPN permission dialog the first time.</li>
</ol>
<figure class="fig">
  <img src="/assets/customtunnel/home.webp" width="540" height="1200" alt="CustomTunnel VPN Home screen showing a disconnected SSH node named Tokyo Edge, upload and download counters, and a Connect button" loading="lazy" decoding="async" />
  <figcaption>The Home screen: status diamond, traffic counters, active node, and a one-tap Connect button.</figcaption>
</figure>
<p>When the status shows CONNECTED, traffic from the selected apps is going through the SSH server. Tap Disconnect, or use the Quick Settings tile, to stop.</p>

<h2 id="udp">UDP, games, and voice calls over SSH</h2>
<p>SSH only forwards TCP. If you open a game, a voice chat, or an app that relies on UDP while connected, those packets have nowhere to go unless a UDP gateway such as <code>badvpn-udpgw</code> is running on the server.</p>
<p>In CustomTunnel VPN, enable the UDP gateway in the node's advanced settings (Gaming Mode) and enter the gateway host and port. The client then carries UDP inside the SSH connection. This is part of the Pro Pass and is mainly useful over SSH and SlowDNS, which cannot carry UDP on their own.</p>

<h2 id="ssh-vs-slowdns">SSH vs SlowDNS: which tunnel?</h2>
<div class="table-wrap">
<table class="cmp">
  <thead><tr><th>&nbsp;</th><th>SSH</th><th>SlowDNS (dnstt)</th></tr></thead>
  <tbody>
    <tr><td>Transport</td><td>TCP over an SSH login</td><td>TCP inside DNS queries</td></tr>
    <tr><td>Typical speed</td><td>Good; limited by server and network</td><td>Slow; DNS is a narrow pipe</td></tr>
    <tr><td>UDP support</td><td>Via UDP gateway</td><td>Via UDP gateway</td></tr>
    <tr><td>Works when only DNS is open</td><td>No</td><td class="yes">Yes</td></tr>
    <tr><td>Requirements</td><td>SSH account</td><td>dnstt server, domain, public key, SSH login</td></tr>
    <tr><td>Best for</td><td>Everyday tunneling</td><td>Restrictive networks</td></tr>
  </tbody>
</table>
</div>
<p><a href="/customtunnel/slowdns-dnstt-android/">How SlowDNS and dnstt work on Android &rarr;</a></p>

<h2 id="split">Route only some apps</h2>
<p>By default every app uses the tunnel. If you want banking apps or local devices to stay on your normal connection, use split tunneling. In the node editor choose a split mode and pick the apps; this is part of the Pro Pass.</p>
<p><a href="/customtunnel/split-tunneling-android/">How split tunneling works on Android &rarr;</a></p>

<h2 id="problems">Common SSH tunnel problems</h2>
<ul>
  <li><strong>Authentication failed</strong> — re-enter the password or key. Copy-paste can add trailing spaces.</li>
  <li><strong>Connection timed out</strong> — the port may be blocked on mobile data or by the server firewall. Try port 443 if your server listens there.</li>
  <li><strong>Connected but no internet</strong> — check DNS. Try a preset DNS such as Cloudflare, or lower the MTU from 1500 to 1400.</li>
  <li><strong>Some apps do not work</strong> — they may need UDP. Enable the UDP gateway.</li>
  <li><strong>Kill switch is active</strong> — after a failed handshake, traffic is held on purpose. Retry or tap Disconnect.</li>
</ul>
<p><a href="/customtunnel/vpn-not-connecting-android/">The full VPN troubleshooting guide &rarr;</a></p>
""",
        "faqs": [
            ("Can I create an SSH tunnel on Android without root?",
             "Yes. Android's VpnService lets an app create a VPN interface without root. CustomTunnel VPN uses it to route TCP traffic through your SSH server."),
            ("Does an SSH tunnel encrypt all my phone traffic?",
             "Traffic that enters the tunnel is encrypted between your phone and the SSH server. Traffic from apps you exclude with split tunneling is not. Beyond the server, traffic follows normal internet rules."),
            ("What port does an SSH tunnel use?",
             "The SSH server's port, usually 22. Many providers use a custom port such as 443 or 2222 to avoid blocked ports."),
            ("Does SSH tunneling support UDP?",
             "Not by itself. SSH forwards TCP only. To carry UDP for games and voice calls, enable the UDP gateway in the node settings and point it at a badvpn-udpgw server."),
            ("Can I use a private key instead of a password?",
             "Yes. Paste the private key into the Private key field. If the key is encrypted, enter its passphrase in the password field."),
        ],
    },
    # ------------------------------------------------------------------ 2
    {
        "slug": "vless-vs-vmess",
        "title": "VLESS vs VMess: Which Xray Protocol Should You Use?",
        "desc": "VLESS and VMess both run through Xray. Compare speed, encryption, REALITY support, and compatibility to pick the right one for your server and phone.",
        "h1": "VLESS vs VMess: which protocol should you use?",
        "standfirst": "Both are Xray/V2Ray protocols carried inside a TLS-like connection, but they were designed for different eras. The short answer: VLESS is the modern default, and VMess is the compatibility choice.",
        "answer": "Choose VLESS when your server supports it. It has a lighter handshake, no extra protocol-level encryption, and works with TLS or VLESS + REALITY. Choose VMess for older panels, older clients, or providers that only issue VMess links.",
        "toc": [
            ("what-they-are", "What VLESS and VMess are"),
            ("compare", "Side-by-side comparison"),
            ("vless", "When to choose VLESS"),
            ("vmess", "When to choose VMess"),
            ("reality", "VLESS + REALITY"),
            ("choose", "Which should you use?"),
            ("android", "Using either on Android"),
            ("faq", "Frequently asked questions"),
        ],
        "body": """
<h2 id="what-they-are">What VLESS and VMess are</h2>
<p>VMess is the original proxy protocol created for V2Ray. It identifies users with a UUID, mixes in time-based authentication, and encrypts the protocol payload itself. It has been supported by nearly every V2Ray panel and client for years.</p>
<p>VLESS was introduced later as a stripped-down replacement. It also uses a UUID, but it removes VMess's built-in encryption and extra framing, leaving a much lighter protocol that relies on the transport (TLS or REALITY) for confidentiality. Fewer moving parts means less overhead and fewer things to break.</p>
<p>Both can run over the same Xray core. On Android they are configured the same way: import a <code>vless://</code> or <code>vmess://</code> link, a QR code, or a subscription entry.</p>

<h2 id="compare">Side-by-side comparison</h2>
<div class="table-wrap">
<table class="cmp">
  <thead><tr><th>&nbsp;</th><th>VLESS</th><th>VMess</th></tr></thead>
  <tbody>
    <tr><td>Released</td><td>2020</td><td>2015</td></tr>
    <tr><td>Protocol encryption</td><td class="no">None built in; relies on TLS or REALITY</td><td class="yes">Built in</td></tr>
    <tr><td>Handshake overhead</td><td class="yes">Low</td><td>Higher</td></tr>
    <tr><td>VLESS + REALITY</td><td class="yes">Supported</td><td class="no">Not supported</td></tr>
    <tr><td>Time-sensitive auth</td><td class="no">No</td><td class="yes">Yes; check the phone clock</td></tr>
    <tr><td>Panel support</td><td class="yes">Wide and growing</td><td class="yes">Very wide, including older panels</td></tr>
    <tr><td>Typical use</td><td>New deployments, TLS and REALITY</td><td>Older servers and compatibility</td></tr>
  </tbody>
</table>
</div>
<p>Raw throughput is usually set by the server's bandwidth and the mobile network, not the protocol. The practical difference is connection setup, overhead, and which transport features you can use.</p>

<h2 id="vless">When to choose VLESS</h2>
<ul>
  <li><strong>Your server or panel offers VLESS</strong> — it is the better default for new setups.</li>
  <li><strong>You want REALITY</strong> — REALITY works only with VLESS.</li>
  <li><strong>You use TLS</strong> — VLESS over TLS is encrypted by the TLS layer and is lean on the wire.</li>
  <li><strong>You want fewer time-related failures</strong> — VLESS does not depend on a tight clock match the way VMess does.</li>
</ul>
<div class="callout">
  <p><strong>Important:</strong> VLESS has no built-in encryption. Use it with TLS or REALITY. A bare VLESS connection without either is not protected.</p>
</div>

<h2 id="vmess">When to choose VMess</h2>
<ul>
  <li><strong>Your provider only gives you VMess.</strong></li>
  <li><strong>You use an older panel or client</strong> that does not list VLESS.</li>
  <li><strong>You want protocol-level encryption even without TLS</strong>, though TLS is still recommended.</li>
</ul>
<p>If VMess authentication fails with a correct UUID, check the phone's date and time. VMess uses time-based authentication, and a large clock skew can cause every handshake to fail.</p>

<h2 id="reality">VLESS + REALITY</h2>
<p>REALITY is a transport layer for VLESS that borrows the TLS handshake of a real destination website. The server does not need to own a domain or install a certificate, and the connection looks like ordinary HTTPS traffic to a normal site.</p>
<p>To use it, choose <strong>VLESS + REALITY</strong> in the node editor and fill in the fields from your server: the UUID, the server address and port, the SNI destination, the public key, and the short ID. <a href="/customtunnel/v2ray-client-android/">See the full V2Ray/Xray setup guide &rarr;</a></p>

<h2 id="choose">Which should you use?</h2>
<ol>
  <li><strong>Does your server support VLESS?</strong> Use VLESS. If REALITY is configured, use VLESS + REALITY.</li>
  <li><strong>Is it a VMess-only server or an old panel?</strong> Use VMess.</li>
  <li><strong>Are you unsure?</strong> Look at the link your provider gave you: it starts with <code>vless://</code> or <code>vmess://</code>. In CustomTunnel VPN, import the link and the protocol is selected for you.</li>
</ol>

<h2 id="android">Using either on Android</h2>
<figure class="fig">
  <img src="/assets/customtunnel/nodes.webp" width="540" height="1200" alt="CustomTunnel VPN Nodes screen with Add node, Import from URI, Scan QR code, and a VLESS-compatible node list" loading="lazy" decoding="async" />
  <figcaption>Nodes screen: add a profile, import a share link, or scan a QR code.</figcaption>
</figure>
<p>CustomTunnel VPN bundles an Xray core and supports both protocols, along with VLESS + REALITY, Trojan, Shadowsocks, and Hysteria 2. Import a link, scan a QR code, or add a subscription URL; the app parses the protocol and fields for you. Basic tunneling is free, and the app is supported by ads.</p>
""",
        "faqs": [
            ("Is VLESS faster than VMess?",
             "VLESS has a lighter handshake and less overhead, so it often connects faster and can use less CPU. Real-world download speed is usually limited by your server and network rather than the protocol."),
            ("Is VLESS encrypted?",
             "VLESS itself has no built-in encryption. Use VLESS over TLS or VLESS + REALITY so the connection is encrypted by the transport layer."),
            ("What is VLESS + REALITY?",
             "REALITY is a transport for VLESS that mimics a real TLS handshake with a destination website. It hides the proxy from simple inspection and does not need a domain or certificate on the server."),
            ("Which protocol does CustomTunnel VPN support?",
             "CustomTunnel VPN supports VMess, VLESS, and VLESS + REALITY, plus SSH, Trojan, Shadowsocks, WireGuard, Hysteria 2, and SlowDNS."),
            ("Why does my VMess node fail with the correct UUID?",
             "VMess uses time-based authentication. Check that the phone's date and time are set automatically, and re-import the link to rule out a copied field."),
        ],
    },
    # ------------------------------------------------------------------ 3
    {
        "slug": "v2ray-client-android",
        "title": "V2Ray and Xray Client for Android: Full Setup Guide",
        "desc": "Use a V2Ray or Xray client on Android to connect vless://, vmess://, trojan://, and ss:// nodes. Import by link, QR, or subscription and route via VpnService.",
        "h1": "How to use a V2Ray or Xray client on Android",
        "standfirst": "V2Ray is the ecosystem; Xray is the maintained core that most servers and apps ship today. A client turns a share link or subscription into a working Android VPN connection.",
        "answer": "Install an Xray-compatible client such as CustomTunnel VPN, import a vless://, vmess://, trojan://, or ss:// link (or a QR code or subscription URL), select the node, and tap Connect. Approve Android's VPN prompt once.",
        "toc": [
            ("what-is", "What V2Ray and Xray are"),
            ("client-server", "Client and server"),
            ("what-to-look-for", "What a good Android client needs"),
            ("steps", "Step-by-step setup"),
            ("import", "Ways to import nodes"),
            ("subscription", "Updating subscriptions"),
            ("problems", "Common problems"),
            ("faq", "Frequently asked questions"),
        ],
        "body": """
<h2 id="what-is">What V2Ray and Xray are</h2>
<p>V2Ray is an open-source proxy platform with its own routing engine and protocols such as VMess and VLESS. Xray is a fork of V2Ray that is now the more actively developed core; it added VLESS and REALITY and is what most panels and Android clients bundle.</p>
<p>When people say "V2Ray client" on Android, they usually mean an app that speaks these protocols and exposes a system VPN interface so ordinary apps can use the connection without proxy settings.</p>

<h2 id="client-server">Client and server</h2>
<p>A V2Ray/Xray client is not a VPN service. It is the app on your phone that connects to a server you already have: a VPS running Xray, a provider's node, or a subscription. You need both sides:</p>
<ul>
  <li><strong>Server:</strong> an Xray/V2Ray endpoint with a protocol (VLESS, VMess, Trojan, Shadowsocks), a transport, and credentials.</li>
  <li><strong>Client:</strong> the Android app that imports those details, opens a VPN interface, and forwards traffic. CustomTunnel VPN is one such client.</li>
</ul>

<h2 id="what-to-look-for">What a good Android client needs</h2>
<div class="features-grid">
  <div class="feature"><h4>Modern core</h4><p>A bundled Xray core with VLESS, REALITY, Trojan, Shadowsocks, and common transports so new server configs work.</p></div>
  <div class="feature"><h4>Real VPN routing</h4><p>Android VpnService with full-device TUN routing, not just a local SOCKS proxy that only some apps can use.</p></div>
  <div class="feature"><h4>Import that fits</h4><p>Paste share links, scan QR codes, load a subscription URL, or import a backup file.</p></div>
  <div class="feature"><h4>Routing controls</h4><p>Split tunneling for selected apps, kill switch, DNS options, IPv6 leak blocking, and LAN bypass.</p></div>
  <div class="feature"><h4>Privacy by design</h4><p>No account, encrypted local storage, and no browsing history collected by the app.</p></div>
  <div class="feature"><h4>Honest limits</h4><p>Clear errors when a field is wrong, and no fake "connected" state before traffic actually passes.</p></div>
</div>

<h2 id="steps">Step-by-step setup</h2>
<ol>
  <li><strong>Install CustomTunnel VPN</strong> from Google Play (Android 7.0 or newer).</li>
  <li><strong>Open Nodes</strong> and tap <strong>Import from URI</strong>, <strong>Scan QR code</strong>, or <strong>Add node</strong>.</li>
  <li><strong>Paste your link or scan the code.</strong> Supported share links include <code>vless://</code>, <code>vmess://</code>, <code>trojan://</code>, <code>ss://</code>, <code>hysteria2://</code>, and <code>wg://</code>.</li>
  <li><strong>Review the parsed fields.</strong> Check host, port, UUID or password, TLS/SNI, and transport settings.</li>
  <li><strong>Save the profile</strong> and select it on Home.</li>
  <li><strong>Tap Connect</strong> and allow the Android VPN prompt.</li>
</ol>
<figure class="fig">
  <img src="/assets/customtunnel/onboarding-import.webp" width="540" height="1200" alt="CustomTunnel VPN onboarding screen explaining import from vless, vmess, trojan, ss, hysteria2 and wg links, QR scanner, and subscriptions" loading="lazy" decoding="async" />
  <figcaption>Share links, full WireGuard configs, QR scanning, and base64 subscription lists are all supported.</figcaption>
</figure>

<h2 id="import">Ways to import nodes</h2>
<div class="table-wrap">
<table class="cmp">
  <thead><tr><th>Method</th><th>Best for</th><th>How it works</th></tr></thead>
  <tbody>
    <tr><td>Share link</td><td>One node</td><td>Paste a single URI; the protocol, host, port, and credentials are parsed.</td></tr>
    <tr><td>Multiple links</td><td>A short list</td><td>Paste several links on separate lines; each becomes a node.</td></tr>
    <tr><td>QR code</td><td>Nodes on another screen</td><td>Use the built-in scanner to read a QR from a panel or another device.</td></tr>
    <tr><td>Subscription URL</td><td>Providers with many nodes</td><td>Paste an http(s) URL that returns a base64 list of share links.</td></tr>
    <tr><td>WireGuard config</td><td>Standard .conf files</td><td>Paste a full WireGuard configuration block; it is converted to a node.</td></tr>
    <tr><td>Backup file</td><td>Moving phones</td><td>Import a CustomTunnel v2 export; profiles are added, nothing is overwritten.</td></tr>
  </tbody>
</table>
</div>

<h2 id="subscription">Updating subscriptions</h2>
<p>Subscription links change as a provider rotates servers. Paste the subscription URL again to add any new nodes; existing profiles are not overwritten. If a provider returns a format that is not a share-link list, the import reports an error instead of guessing.</p>
<p>Every node stores its own settings, including DNS, split-tunnel list, transport, and notes, so you can keep separate configurations for work, travel, and home.</p>

<h2 id="problems">Common problems</h2>
<ul>
  <li><strong>Link not recognized</strong> — make sure you copied the entire URI and that the scheme is one of the supported ones.</li>
  <li><strong>Node connects then drops</strong> — check the server load and try another port or transport; on restrictive networks, TCP/TLS or REALITY often works when direct UDP does not.</li>
  <li><strong>Connected but apps cannot browse</strong> — check DNS and MTU. <a href="/customtunnel/vpn-not-connecting-android/">Work through the 10 fixes &rarr;</a></li>
  <li><strong>REALITY node fails</strong> — re-check the public key, short ID, and SNI exactly as issued by the server.</li>
  <li><strong>Subscription expired</strong> — renew it with the provider and import the link again.</li>
</ul>
<div class="callout">
  <p><strong>Use only servers you are authorized to use.</strong> A V2Ray/Xray client is a tool; your provider's terms and local law still apply.</p>
</div>
""",
        "faqs": [
            ("Do I need my own V2Ray or Xray server?",
             "Yes, or a server from a provider. CustomTunnel VPN is a client and does not include or operate VPN servers."),
            ("Is V2Ray and Xray the same thing?",
             "Xray is a fork of V2Ray and the core most actively maintained today. It supports the same VMess protocol and adds VLESS and REALITY. Clients that bundle Xray can use both."),
            ("Can I import multiple nodes at once?",
             "Yes. Paste several share links on separate lines, or use a subscription URL that returns a base64 list of links."),
            ("Does CustomTunnel VPN need root?",
             "No. It uses Android's VpnService, so it works on stock, unrooted Android 7.0 and newer."),
            ("What is the difference between a proxy and a VPN?",
             "A proxy usually applies only to apps configured to use it. CustomTunnel VPN creates a system VPN interface so ordinary apps route through the tunnel without per-app proxy settings."),
        ],
    },
    # ------------------------------------------------------------------ 4
    {
        "slug": "wireguard-vs-openvpn-android",
        "title": "WireGuard vs OpenVPN on Android: Which One Is Faster?",
        "desc": "Compare WireGuard and OpenVPN on Android for speed, battery life, connection time, and compatibility. See when each protocol is the better choice.",
        "h1": "WireGuard vs OpenVPN on Android",
        "standfirst": "WireGuard is newer and leaner; OpenVPN is older and almost everywhere. On a phone, the difference you notice is connection time and battery, not always raw download speed.",
        "answer": "WireGuard usually connects faster and uses less battery on Android because it has a small codebase and a simpler handshake. OpenVPN is more widely supported and can run over TCP 443 when UDP is blocked. Pick WireGuard when your server offers it; pick OpenVPN when your provider requires it.",
        "toc": [
            ("how", "How they differ"),
            ("compare", "Comparison table"),
            ("wireguard", "WireGuard strengths and limits"),
            ("openvpn", "OpenVPN strengths and limits"),
            ("choose", "Which should you choose?"),
            ("setup", "Using WireGuard on Android"),
            ("customtunnel", "CustomTunnel VPN and OpenVPN"),
            ("faq", "Frequently asked questions"),
        ],
        "body": """
<h2 id="how">How they differ</h2>
<p>OpenVPN started in 2001 and grew into a large, configurable TLS-based VPN. It has years of deployment history, many cipher options, and support for both UDP and TCP transport.</p>
<p>WireGuard was released in 2018 with a deliberately small codebase and a fixed set of modern cryptography. It runs over UDP only, connects with a one-round-trip handshake, and keeps little state. That design is why it is fast to reconnect on mobile networks.</p>

<h2 id="compare">Comparison table</h2>
<div class="table-wrap">
<table class="cmp">
  <thead><tr><th>&nbsp;</th><th>WireGuard</th><th>OpenVPN</th></tr></thead>
  <tbody>
    <tr><td>Transport</td><td>UDP only</td><td>UDP or TCP</td></tr>
    <tr><td>Handshake</td><td class="yes">1 round trip, simple</td><td>Multi-step TLS handshake</td></tr>
    <tr><td>Reconnect after network change</td><td class="yes">Very fast</td><td>Slower</td></tr>
    <tr><td>Codebase</td><td class="yes">Small and auditable</td><td>Large, many options</td></tr>
    <tr><td>Battery impact on mobile</td><td class="yes">Usually lower</td><td>Higher</td></tr>
    <tr><td>Works on UDP-blocked Wi-Fi</td><td class="no">No, unless wrapped by another tunnel</td><td class="yes">Yes, with TCP 443</td></tr>
    <tr><td>Configuration</td><td>One short config or QR</td><td>Profiles, certificates, many options</td></tr>
    <tr><td>Support in providers</td><td>Wide and growing</td><td>Very wide, especially older services</td></tr>
  </tbody>
</table>
</div>
<p>Raw throughput can be similar on a fast network. The mobile experience differs most in connection setup, roaming, and battery use.</p>

<h2 id="wireguard">WireGuard strengths and limits</h2>
<p><strong>Strengths:</strong> quick reconnects when switching between Wi-Fi and mobile data, low overhead, easy configuration from a QR code or .conf file, and a small attack surface.</p>
<p><strong>Limits:</strong> WireGuard is UDP only. Some Wi-Fi networks, hotels, and carriers block UDP, and WireGuard has no built-in TCP fallback. It is also easy to identify as WireGuard traffic on a network that looks for it, unlike TLS-based protocols.</p>

<h2 id="openvpn">OpenVPN strengths and limits</h2>
<p><strong>Strengths:</strong> mature ecosystem, TCP 443 fallback when UDP is blocked, many providers, and optional extra layers such as TLS auth and certificate-based setup.</p>
<p><strong>Limits:</strong> heavier handshake and larger codebase, slower to connect, usually more battery on a phone, and more complex configuration.</p>

<h2 id="choose">Which should you choose?</h2>
<ol>
  <li><strong>Your provider offers WireGuard</strong> — use WireGuard. It is the better default on Android.</li>
  <li><strong>You need TCP 443</strong> to get past a blocked network — use OpenVPN over TCP, or an Xray TLS/REALITY node.</li>
  <li><strong>Your provider only supports OpenVPN</strong> — use the official OpenVPN app or your provider's app; CustomTunnel VPN does not implement OpenVPN.</li>
  <li><strong>You want one client for several protocols</strong> — CustomTunnel VPN supports WireGuard alongside VLESS, VMess, REALITY, Trojan, Shadowsocks, Hysteria 2, SSH, and SlowDNS.</li>
</ol>

<h2 id="setup">Using WireGuard on Android</h2>
<p>CustomTunnel VPN accepts a WireGuard configuration in three ways: paste a full <code>.conf</code> block, import a <code>wg://</code> or <code>wireguard://</code> link, or scan the QR code your server's panel shows. The node stores the interface private key, peer public key, local address, allowed IPs, and optional preshared key.</p>
<ol>
  <li>Open <strong>Nodes</strong> and tap <strong>Add node</strong> or <strong>Import from URI</strong>.</li>
  <li>Choose <strong>WireGuard</strong> or paste the configuration.</li>
  <li>Check the local address (for example <code>10.0.0.2/32</code>), peer public key, and endpoint.</li>
  <li>Save, select the node, and tap <strong>Connect</strong>.</li>
</ol>

<h2 id="customtunnel">CustomTunnel VPN and OpenVPN</h2>
<div class="callout callout-warn">
  <p><strong>Not supported:</strong> CustomTunnel VPN supports WireGuard but does not include OpenVPN. If your server only offers OpenVPN, use the official OpenVPN Connect app. If you control the server, you can run Xray (VLESS/REALITY/Trojan) alongside WireGuard for a TCP fallback.</p>
</div>
""",
        "faqs": [
            ("Is WireGuard more secure than OpenVPN?",
             "Both are considered secure when configured properly. WireGuard uses a small, modern cryptographic core and is easier to audit; OpenVPN is older, more configurable, and widely reviewed. Configuration mistakes, not the protocol choice, are the usual risk."),
            ("Can WireGuard run over TCP?",
             "No. WireGuard is UDP only. If UDP is blocked, use OpenVPN over TCP or a TLS-based Xray protocol such as VLESS + REALITY."),
            ("Why is WireGuard blocked on some Wi-Fi?",
             "Because the network blocks UDP or recognises WireGuard. There is no TCP fallback built into the protocol."),
            ("Can I import a WireGuard .conf file into CustomTunnel VPN?",
             "Yes. Paste the full configuration block into the importer, or add the fields manually in the node editor."),
            ("Does CustomTunnel VPN support OpenVPN?",
             "No. CustomTunnel VPN supports nine protocols including WireGuard, but not OpenVPN. Use the official OpenVPN app for OpenVPN-only servers."),
        ],
    },
    # ------------------------------------------------------------------ 5
    {
        "slug": "split-tunneling-android",
        "title": "How Split Tunneling Works on Android VPN (No Root)",
        "desc": "Split tunneling on Android lets some apps use the VPN while others go direct. Learn how per-app routing works, when to use it, and how to set it up without root.",
        "h1": "Split tunneling on Android: route only the apps you choose",
        "standfirst": "A full-device VPN sends everything through the tunnel. Split tunneling changes that rule for individual apps, so only the traffic you care about is routed.",
        "answer": "Split tunneling is a VPN routing mode where selected apps use the tunnel and everything else connects directly (or the reverse). On Android it is handled inside the VPN app through VpnService, so it does not need root. In CustomTunnel VPN it is available with the 6-hour Pro Pass.",
        "toc": [
            ("what", "What split tunneling is"),
            ("include-exclude", "Include vs exclude"),
            ("why", "When it helps"),
            ("setup", "Set it up in CustomTunnel VPN"),
            ("caveats", "Privacy and security caveats"),
            ("troubleshoot", "Troubleshooting"),
            ("faq", "Frequently asked questions"),
        ],
        "body": """
<h2 id="what">What split tunneling is</h2>
<p>Android's VPN service can route the whole device through one tunnel. Split tunneling adds a filter: the VPN app tells Android which installed packages should use the VPN interface and which should keep using the normal connection.</p>
<p>The filtering happens on the phone, not on the server. It does not need root, a custom ROM, or a firewall app.</p>

<h2 id="include-exclude">Include vs exclude</h2>
<div class="table-wrap">
<table class="cmp">
  <thead><tr><th>&nbsp;</th><th>Only selected apps</th><th>All except selected apps</th></tr></thead>
  <tbody>
    <tr><td>Also called</td><td>Include mode / allow list</td><td>Exclude mode / block list</td></tr>
    <tr><td>Apps in the list</td><td class="yes">Use the VPN</td><td class="no">Bypass the VPN</td></tr>
    <tr><td>Other apps</td><td>Go direct</td><td class="yes">Use the VPN</td></tr>
    <tr><td>Typical use</td><td>A browser or a work app only</td><td>Keep banking, casting, or local apps off the tunnel</td></tr>
  </tbody>
</table>
</div>
<p>In CustomTunnel VPN the node editor offers both modes. You pick the mode and tick the apps; each node keeps its own list, so a work node and a travel node can route differently.</p>

<h2 id="why">When it helps</h2>
<ul>
  <li><strong>Banking and authentication apps</strong> that dislike unusual network routes.</li>
  <li><strong>Streaming and local media</strong> that should use your normal connection.</li>
  <li><strong>Smart home and printer apps</strong> that need to reach devices on your LAN.</li>
  <li><strong>Testing a new server</strong> with one browser before routing the whole phone.</li>
  <li><strong>Battery and speed</strong> when only a couple of apps need the tunnel.</li>
</ul>

<h2 id="setup">Set it up in CustomTunnel VPN</h2>
<ol>
  <li><strong>Unlock the Pro Pass.</strong> Per-app split tunneling is a Pro tool. Open the Home chip and watch a short rewarded video to unlock it for 6 hours; basic tunneling stays free.</li>
  <li><strong>Open Nodes</strong> and edit the node you want to configure.</li>
  <li><strong>Find Split tunneling</strong> in the node editor and choose <strong>Only selected apps</strong> or <strong>All except selected apps</strong>.</li>
  <li><strong>Tick the apps</strong> you want to include or exclude.</li>
  <li><strong>Save the profile</strong> and reconnect so the new route list takes effect.</li>
</ol>
<figure class="fig">
  <img src="/assets/customtunnel/onboarding-gaming.webp" width="540" height="1200" alt="CustomTunnel VPN onboarding screen describing per-node routing, split tunneling, and UDPGW for games" loading="lazy" decoding="async" />
  <figcaption>Each node keeps its own split-tunnel list, DNS, and transport settings.</figcaption>
</figure>

<h2 id="caveats">Privacy and security caveats</h2>
<ul>
  <li><strong>Bypassed apps see your real IP.</strong> Split tunneling is a routing choice, not a hiding feature. If a bypassed app connects directly, it reveals your network address to that service.</li>
  <li><strong>DNS follows the VPN app.</strong> The app's DNS settings apply to traffic inside the tunnel; bypassed apps may use the network's DNS.</li>
  <li><strong>It is not a firewall.</strong> Split tunneling does not stop an app from making its own network requests. Use Android's per-app network controls if you need to block an app.</li>
  <li><strong>Some apps detect a VPN.</strong> A banking app inside the tunnel may still refuse to run; exclude it instead.</li>
  <li><strong>Reconnect after changes.</strong> Android builds the route list when the VPN starts, so new selections apply on the next connection.</li>
</ul>

<h2 id="troubleshoot">Troubleshooting</h2>
<ul>
  <li><strong>An app still bypasses the VPN</strong> — confirm the mode. In "only selected apps" mode, an unticked app goes direct.</li>
  <li><strong>A local device is unreachable</strong> — exclude the app that talks to it, or enable LAN bypass in Config.</li>
  <li><strong>Changes have no effect</strong> — disconnect and reconnect after saving the node.</li>
  <li><strong>An app disappears from the list</strong> — re-open the editor after installing new apps; the list is read from the system.</li>
</ul>
<p>Split tunneling works with any protocol the app supports: SSH, SlowDNS, VLESS, VMess, REALITY, Trojan, Shadowsocks, WireGuard, and Hysteria 2.</p>
""",
        "faqs": [
            ("Is split tunneling safe?",
             "It is a routing feature, not a security boundary. Apps you bypass connect directly and expose your real IP to those services. Use include mode when you only want specific apps tunneled."),
            ("Does split tunneling work on Android without root?",
             "Yes. Android's VpnService lets the VPN app select which apps use the tunnel, so no root is needed."),
            ("Is split tunneling free in CustomTunnel VPN?",
             "Basic tunneling is free. Per-app split tunneling is a Pro tool unlocked for 6 hours by watching a short rewarded video."),
            ("Does split tunneling work with WireGuard, VLESS, and SSH?",
             "Yes. The route list is applied to the app's VPN interface, so it works with every protocol: SSH, SlowDNS, VLESS, VMess, REALITY, Trojan, Shadowsocks, WireGuard, and Hysteria 2."),
            ("Why does my bank app still detect a VPN?",
             "Exclude it from the tunnel or switch to include mode with only the apps you want. Some apps also check other signals and may still warn."),
        ],
    },
    # ------------------------------------------------------------------ 6
    {
        "slug": "vpn-not-connecting-android",
        "title": "VPN Not Connecting on Android? 10 Proven Fixes to Try",
        "desc": "VPN won't connect on Android? Fix credentials, server address, VPN conflicts, DNS, MTU, battery limits, and blocked ports with 10 checks for most cases.",
        "h1": "VPN not connecting on Android? Work through these 10 fixes",
        "standfirst": "Most failed connections are not mysterious. They are a wrong field, an expired subscription, a conflicting VPN, or a port the current network blocks. Work down the list.",
        "answer": "First check that another VPN or Android's always-on VPN is not active, then re-check the server address, port, and credentials. If the app connects but there is no internet, test DNS and lower the MTU. Many failures are a mistyped UUID, an expired subscription, or a blocked UDP port.",
        "toc": [
            ("fix-1", "1. Rule out another VPN"),
            ("fix-2", "2. Match protocol and port"),
            ("fix-3", "3. Re-enter credentials"),
            ("fix-4", "4. Check the server is reachable"),
            ("fix-5", "5. Refresh an expired subscription"),
            ("fix-6", "6. Fix TLS and REALITY fields"),
            ("fix-7", "7. Check date and time"),
            ("fix-8", "8. Change DNS and IPv6"),
            ("fix-9", "9. Lower the MTU"),
            ("fix-10", "10. Stop the system killing the VPN"),
            ("connected-no-internet", "Connected but no internet"),
            ("faq", "Frequently asked questions"),
        ],
        "body": """
<h2 id="fix-1">1. Rule out another VPN or always-on VPN</h2>
<p>Android allows one active VPN at a time. If another VPN app is running, or an always-on VPN is configured, the new connection cannot start.</p>
<ul>
  <li>Open <strong>Settings &rarr; Network &amp; internet &rarr; VPN</strong> and disconnect or forget old profiles.</li>
  <li>Open <strong>Settings &rarr; Apps &rarr; Special app access &rarr; VPN</strong> (wording varies by manufacturer) and check the always-on VPN setting.</li>
  <li>Close other VPN or proxy apps, including built-in "private DNS" apps that create a VPN.</li>
</ul>

<h2 id="fix-2">2. Match the protocol and port to the server</h2>
<p>A common mistake is creating an SSH node for a VLESS server, or typing the wrong port. Default ports in CustomTunnel VPN:</p>
<div class="table-wrap">
<table class="cmp">
  <thead><tr><th>Protocol</th><th>Default port</th></tr></thead>
  <tbody>
    <tr><td>SSH</td><td>22</td></tr>
    <tr><td>VMess / VLESS / VLESS + REALITY / Trojan</td><td>443</td></tr>
    <tr><td>Shadowsocks</td><td>8388</td></tr>
    <tr><td>WireGuard</td><td>51820</td></tr>
    <tr><td>Hysteria 2</td><td>443 (UDP)</td></tr>
    <tr><td>SlowDNS</td><td>53 (DNS resolver)</td></tr>
  </tbody>
</table>
</div>

<h2 id="fix-3">3. Re-enter the credentials carefully</h2>
<p>Copy from the server panel into the app rather than retyping long strings. Watch for a trailing space, a missing character, or the wrong field: VLESS/VMess need a UUID, Trojan/Shadowsocks need a password, SSH needs a password or key, and WireGuard needs keys and a local address.</p>
<p>If you imported a share link, delete the node and import the link again instead of editing fields by hand.</p>

<h2 id="fix-4">4. Make sure the server is reachable</h2>
<ul>
  <li><strong>Provider dashboard</strong> — is the node online and the subscription active?</li>
  <li><strong>Another network</strong> — try mobile data versus Wi-Fi to see whether the current network is blocking the port.</li>
  <li><strong>Server firewall</strong> — for your own VPS, confirm the port is open in the cloud firewall and the service is running.</li>
  <li><strong>Ping or test</strong> — in CustomTunnel VPN, tap the node's ping control or use Find fastest server to see whether it responds.</li>
</ul>

<h2 id="fix-5">5. Refresh an expired subscription</h2>
<p>Provider nodes change and subscriptions expire. Import the subscription URL again; new nodes are added and existing profiles are not overwritten. If the server was removed by the provider, delete the dead node.</p>

<h2 id="fix-6">6. Fix TLS and REALITY fields</h2>
<p>For VLESS + REALITY, every field must match the server: SNI destination, public key, and short ID. For TLS nodes, check the SNI and that TLS is enabled for a server that expects it. For Hysteria 2 with a self-signed certificate, enter the certificate's SHA-256 pin if your server requires it.</p>

<h2 id="fix-7">7. Check the phone's date and time</h2>
<p>VMess authentication and TLS certificates both depend on the clock. Set time to automatic in Android settings. A clock that is hours or days off can make every login fail even with correct credentials.</p>

<h2 id="fix-8">8. Change DNS and IPv6 settings</h2>
<ul>
  <li>In <strong>Config</strong>, try a DNS preset such as Cloudflare or Google instead of System.</li>
  <li>Turn on <strong>DNS over HTTPS</strong> if the local network tampers with DNS.</li>
  <li>Keep <strong>Allow IPv6</strong> off. When off, the app captures and blocks IPv6 to prevent leaks; on a broken IPv6 network, allowing it can cause timeouts.</li>
</ul>

<h2 id="fix-9">9. Lower the MTU</h2>
<p>If the app says connected but pages hang or only small messages get through, the tunnel MTU may be too high for the path. Lower the tunnel MTU from 1500 to 1400, then 1280, and reconnect. For WireGuard nodes, adjust the WireGuard MTU (default 1420).</p>

<h2 id="fix-10">10. Stop the system from killing the VPN</h2>
<p>Aggressive battery savers can stop a VPN service in the background. Open Android's app info for CustomTunnel VPN and set battery usage to unrestricted, and allow background activity on manufacturers that add their own battery manager. If you use the Quick Settings tile, keep the app's notification enabled so the foreground service stays alive.</p>

<h2 id="connected-no-internet">If it says connected but there is no internet</h2>
<ol>
  <li>Retry with a preset DNS or DoH.</li>
  <li>Lower the MTU (see fix 9).</li>
  <li>Disable IPv6.</li>
  <li>Check split tunneling: an app in the bypass list may be trying to reach a resource that requires the tunnel, or vice versa.</li>
  <li>If the node is your own server, confirm IP forwarding and NAT are enabled on it.</li>
</ol>
<div class="callout callout-warn">
  <p><strong>Seeing a BLOCKED status with "kill switch active"?</strong> That is expected after a failed handshake: the app holds traffic so nothing leaks while it retries. Fix the underlying error, then tap Try again or Disconnect.</p>
</div>
""",
        "faqs": [
            ("Why does my VPN say connected but there is no internet?",
             "The tunnel is up but name resolution or packet size is failing. Try a preset DNS or DNS over HTTPS, disable IPv6, and lower the tunnel MTU to 1400 or 1280."),
            ("Why does Android keep asking to approve the VPN?",
             "Android asks for consent when a VPN profile is new, after the app is reinstalled, or when the previous approval was revoked. Approve it once; you can revoke it any time in Android Settings under VPN."),
            ("Why is my VPN blocked on mobile data but works on Wi-Fi?",
             "The carrier may block the protocol or port. WireGuard and Hysteria 2 use UDP and are often blocked; try a TCP/TLS protocol such as VLESS + REALITY, Trojan, or SSH on port 443."),
            ("Does battery optimization disconnect the VPN?",
             "Yes, on some phones. Set the VPN app's battery usage to unrestricted and keep its notification enabled."),
            ("What is the kill switch message in CustomTunnel VPN?",
             "When a handshake fails, the app can hold all traffic so nothing leaks while retrying. The status shows BLOCKED and the reason. Fix the error, then retry or disconnect."),
        ],
    },
    # ------------------------------------------------------------------ 7
    {
        "slug": "slowdns-dnstt-android",
        "title": "How to Use SlowDNS on Android: dnstt DNS Tunneling",
        "desc": "SlowDNS tunnels TCP over DNS using dnstt for networks that block most traffic. Learn what you need, how to configure it on Android, and what speed to expect.",
        "h1": "SlowDNS on Android: DNS tunneling with dnstt",
        "standfirst": "When a Wi-Fi network allows DNS but blocks almost everything else, a DNS tunnel can still get a connection through. SlowDNS is the slowest option in the app, and sometimes the only one that works.",
        "answer": "SlowDNS sends TCP traffic inside DNS queries using dnstt. You need a dnstt server with a domain and its public key, plus an SSH login. Add a SlowDNS node in CustomTunnel VPN with the tunnel domain, resolver, server public key, and SSH credentials, then connect.",
        "toc": [
            ("what", "What SlowDNS and dnstt are"),
            ("when", "When it helps"),
            ("need", "What you need"),
            ("steps", "Set up a SlowDNS node"),
            ("speed", "What speed to expect"),
            ("udpgw", "UDP and gaming over SlowDNS"),
            ("problems", "Common problems"),
            ("faq", "Frequently asked questions"),
        ],
        "body": """
<h2 id="what">What SlowDNS and dnstt are</h2>
<p>DNS tunneling hides another protocol inside DNS queries and responses. A client asks a DNS resolver for specially crafted names; the resolver forwards them to an authoritative server you control; that server answers with data from the tunnel. Because almost every network allows DNS, the tunnel can survive where normal VPN ports are blocked.</p>
<p><strong>dnstt</strong> is a modern DNS tunnel that carries TCP streams inside DNS. "SlowDNS" in CustomTunnel VPN is the profile type that uses the bundled dnstt library and then runs an SSH login over the tunnel. It is a real connection, not a browser trick.</p>

<h2 id="when">When it helps</h2>
<ul>
  <li>Public Wi-Fi that blocks VPN ports but still resolves DNS.</li>
  <li>Captive portals or networks where UDP is blocked and TCP to most ports times out.</li>
  <li>Emergency access to a server you control when other protocols fail.</li>
</ul>
<p>It is not for streaming, large downloads, or video calls. Use it when you need connectivity, then switch back to a faster protocol when the network allows it.</p>

<h2 id="need">What you need</h2>
<ul>
  <li><strong>A domain</strong> delegated to a dnstt server, with a tunnel zone such as <code>t.example.com</code>.</li>
  <li><strong>The dnstt server's public key</strong> (64 hex characters).</li>
  <li><strong>A DNS resolver</strong> the phone can reach, written as <code>udp://1.1.1.1:53</code>, <code>dot://1.1.1.1:853</code>, or <code>https://1.1.1.1/dns-query</code>.</li>
  <li><strong>An SSH login</strong> on the dnstt server: username and password or private key.</li>
  <li><strong>Android 7.0+</strong> and CustomTunnel VPN. No root is needed.</li>
</ul>

<h2 id="steps">Set up a SlowDNS node</h2>
<ol>
  <li><strong>Open Nodes &rarr; Add node</strong> and choose <strong>SlowDNS</strong> as the protocol.</li>
  <li><strong>Enter the host and port</strong> for the SSH login carried over the tunnel, and the username and password or private key.</li>
  <li><strong>Open the DNS tunnel section</strong> and fill in the tunnel domain, the resolver, and the server public key exactly as provided.</li>
  <li><strong>Optional:</strong> enable the UDP gateway if you need UDP over the tunnel.</li>
  <li><strong>Save the profile</strong>, select it on Home, and tap <strong>Connect</strong>.</li>
</ol>
<div class="callout">
  <p><strong>Resolver formats:</strong> <code>udp://1.1.1.1:53</code>, <code>dot://1.1.1.1:853</code>, or <code>https://1.1.1.1/dns-query</code>. Use a resolver that allows the DNS queries your server needs; some public resolvers rate-limit or block tunneling patterns.</p>
</div>

<h2 id="speed">What speed to expect</h2>
<p>DNS is a narrow channel: each query and response carries a small amount of data and must make a round trip to the resolver and your server. Expect web pages to load slowly and large transfers to be impractical. Latency is high even on a fast connection because every packet is wrapped in DNS.</p>
<p>If speed matters more than reachability, use VLESS + REALITY or Trojan over TLS, which look like normal HTTPS traffic and are much faster on networks that do not block them.</p>

<h2 id="udpgw">UDP and gaming over SlowDNS</h2>
<p>SlowDNS carries TCP. For UDP, enable the UDP gateway (Gaming Mode) in the node and point it at a badvpn-udpgw server. This lets games and voice apps send UDP inside the tunnel, with the same slow DNS transport underneath. Gaming over SlowDNS is only practical for turn-based or lightweight use.</p>

<h2 id="problems">Common problems</h2>
<ul>
  <li><strong>The node will not save</strong> — the tunnel domain, resolver, public key, and SSH username are all required. Check for trailing spaces.</li>
  <li><strong>No response from the DNS tunnel</strong> — confirm the domain is delegated to your dnstt server and the public key matches it.</li>
  <li><strong>Works on one resolver, fails on another</strong> — some resolvers treat unusual DNS queries as abuse. Try another resolver or DoT/DoH.</li>
  <li><strong>Connects then stalls</strong> — the DNS path may be lossy. Retry; for large downloads switch protocols.</li>
  <li><strong>Authentication fails</strong> — the SSH login is separate from the dnstt key. Re-check the SSH username and password or key.</li>
</ul>
<div class="callout callout-warn">
  <p><strong>Use responsibly.</strong> Tunnel only through domains and servers you are authorized to use, and follow the network provider's rules and local law.</p>
</div>
""",
        "faqs": [
            ("What is SlowDNS?",
             "SlowDNS is a DNS tunneling mode in CustomTunnel VPN that uses dnstt to carry TCP traffic inside DNS queries, usually to reach networks that block normal VPN traffic."),
            ("Why is SlowDNS so slow?",
             "Every packet makes a round trip through a DNS resolver and the server, and DNS messages are small. That makes DNS tunneling much slower than a normal tunnel."),
            ("Does SlowDNS need root on Android?",
             "No. CustomTunnel VPN uses Android's VpnService and the bundled dnstt library, so root is not required."),
            ("Does SlowDNS support UDP?",
             "SlowDNS carries TCP. To send UDP, enable the UDP gateway in the node settings and connect it to a badvpn-udpgw server."),
            ("Can I use my own dnstt server?",
             "Yes. You need a domain delegated to the dnstt server, its public key, a DNS resolver, and an SSH login on that server."),
        ],
    },
]
