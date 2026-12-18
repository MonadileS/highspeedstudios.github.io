# Content for the DeckView problem-guide pages.
# Each entry becomes /deckview/<slug>/ with Article + BreadcrumbList + FAQPage markup.

GUIDES = [
    # ------------------------------------------------------------------ 1
    {
        "slug": "open-pptx-on-android",
        "title": "How to Open a PPTX File on Android (3 Working Ways)",
        "desc": "Learn how to open a .pptx file on Android with Google Slides, Microsoft PowerPoint, or DeckView, with steps, a comparison, and fixes when no app opens it.",
        "h1": "How to open a PPTX file on Android",
        "standfirst": "Android has no built-in PowerPoint renderer, so a .pptx file does nothing until an installed app claims it. These are the three ways that work, and how they differ.",
        "answer": "Tap the .pptx file in Files, Downloads, or your cloud app. If Android asks which app to use, choose Google Slides, Microsoft PowerPoint, or DeckView. If no app appears, install a viewer first, then use Open with and pick it.",
        "toc": [
            ("before", "Before you start"),
            ("google-slides", "Method 1: Google Slides"),
            ("powerpoint", "Method 2: Microsoft PowerPoint"),
            ("deckview", "Method 3: DeckView"),
            ("compare", "Which one should you use?"),
            ("still-wont-open", "If the file still won't open"),
            ("faq", "Frequently asked questions"),
        ],
        "body": """
<h2 id="before">Before you start: which file do you have?</h2>
<p>A <code>.pptx</code> file is a PowerPoint presentation saved in the Office Open XML format, the default since PowerPoint 2007. If the file ends in <code>.ppt</code>, it is the older binary format from PowerPoint 97-2003, and some Android viewers will refuse it. The difference matters, and it is explained in <a href="/deckview/pptx-vs-ppt/">PPTX vs PPT</a>.</p>
<p>Android itself cannot draw a slide. The file opens only when an app registers for the <code>.pptx</code> type, which is why the same file can open on a laptop and appear to do nothing on a phone.</p>
<p>There are three realistic options. Pick by what you need to do next: edit the deck, stay inside Microsoft's ecosystem, or simply read and present it.</p>

<h2 id="google-slides">Method 1: Google Slides (best for editing)</h2>
<p>Google Slides is free, works on Android, and is already installed on many phones. It opens .pptx files by converting them into Google Slides presentations.</p>
<ol>
  <li>Install <strong>Google Slides</strong> from Google Play and sign in with a Google account.</li>
  <li>Open Files or Downloads, long-press the .pptx, and choose <strong>Open with</strong> &rarr; <strong>Slides</strong>. You can also open Slides, tap the plus button, and choose <strong>Open file</strong>.</li>
  <li>Slides uploads the file to Google Drive and converts it. The first import needs an internet connection.</li>
  <li>Read or edit the deck. Changes save to Drive automatically.</li>
</ol>
<p><strong>What it is good at:</strong> editing, comments, sharing a link, and opening the same deck on any device.</p>
<p><strong>What it costs you:</strong> a Google account, an upload to Drive, and small layout shifts when a deck uses fonts that Google does not have. Animations and transitions do not survive the conversion exactly.</p>

<h2 id="powerpoint">Method 2: Microsoft PowerPoint (best if you already use Office)</h2>
<p>The Microsoft PowerPoint app opens .pptx files with the highest fidelity because it is the same engine that made them.</p>
<ol>
  <li>Install <strong>Microsoft PowerPoint</strong> from Google Play.</li>
  <li>Sign in with a Microsoft account. Viewing a deck on a phone is free.</li>
  <li>Open the file from the app's <strong>Open</strong> tab, or tap it in Files and choose PowerPoint in the Android chooser.</li>
  <li>Rotate the phone or use the slideshow button to present.</li>
</ol>
<p><strong>What it is good at:</strong> Office fidelity, speaker notes, animations, and editing on a phone. If your team already lives in Microsoft 365, this is the familiar choice.</p>
<p><strong>What it costs you:</strong> a sign-in, OneDrive for cloud features, and a Microsoft 365 subscription for some editing features on tablets. On a phone, basic viewing and light editing are free.</p>

<h2 id="deckview">Method 3: DeckView (best for opening and presenting without an account)</h2>
<p>DeckView is a free viewer built for exactly this job: open a .pptx, read it, present it. It does not ask for an account and does not upload the deck.</p>
<ol>
  <li>Install <strong>DeckView</strong> from Google Play on Android 7.0 or newer.</li>
  <li>Tap <strong>Import</strong> and pick the .pptx with Android's file picker. Downloads, Files, Google Drive, OneDrive, and Dropbox all appear if they are installed.</li>
  <li>The deck is copied into the app's private storage and appears in your library with a cover and slide count.</li>
  <li>Tap it to open, rotate to landscape, and present with the slide rail, swipe, zoom, and fullscreen.</li>
</ol>
<figure class="fig">
  <img src="/assets/deckview/viewer-rail.webp" width="1200" height="540" alt="A .pptx sales proposal open in DeckView's landscape presentation mode with the slide rail showing thumbnails" loading="lazy" decoding="async" />
  <figcaption>DeckView opens the .pptx directly, with the deck's real slides and a thumbnail rail.</figcaption>
</figure>
<p><strong>What it is good at:</strong> speed and privacy. No sign-in, no cloud conversion, no waiting. Rendering and presenting work offline, and the library is the only screen that shows an ad.</p>
<p><strong>What it costs you:</strong> it is a viewer. You cannot edit, create, or convert files, and animations are shown in their final layout rather than replayed.</p>

<h2 id="compare">Which one should you use?</h2>
<div class="table-wrap">
<table class="cmp">
  <thead><tr><th>&nbsp;</th><th>Google Slides</th><th>PowerPoint app</th><th>DeckView</th></tr></thead>
  <tbody>
    <tr><td>Account required</td><td>Google account</td><td>Microsoft account</td><td class="yes">No</td></tr>
    <tr><td>Uploads the file</td><td>To Google Drive</td><td>To OneDrive for cloud features</td><td class="yes">No</td></tr>
    <tr><td>Works offline</td><td>Only files marked for offline use</td><td>Yes, if saved on the device</td><td class="yes">Yes</td></tr>
    <tr><td>Edit slides</td><td class="yes">Yes</td><td class="yes">Yes</td><td class="no">No</td></tr>
    <tr><td>Presentation mode</td><td class="yes">Yes</td><td class="yes">Yes</td><td class="yes">Yes</td></tr>
    <tr><td>Price</td><td>Free</td><td>Free to view; Microsoft 365 for some editing</td><td>Free, ads on the library only</td></tr>
    <tr><td>Best for</td><td>Editing and sharing</td><td>Office users</td><td>Opening and presenting</td></tr>
  </tbody>
</table>
</div>
<p>If you need to change the deck, use Slides or PowerPoint. If you need to read or present a deck someone sent you, DeckView is the shortest path: no sign-in, no upload, no cloud conversion.</p>

<h2 id="still-wont-open">If the file still won't open</h2>
<p>Three checks solve most cases: confirm the extension is <code>.pptx</code>, make sure the file is fully downloaded rather than a cloud placeholder, and choose the app explicitly with <strong>Open with</strong>.</p>
<p><a href="/deckview/pptx-wont-open-android/">The full troubleshooting guide covers nine fixes, from corrupt downloads to password-protected decks &rarr;</a></p>
<div class="callout">
  <p><strong>Opening from WhatsApp or Gmail?</strong> Save the attachment to Downloads first, then open it. Chat apps sometimes hand Android a temporary file that the viewer cannot read.</p>
</div>
""",
        "faqs": [
            ("Can Android open a .pptx file without an app?",
             "No. Android does not include a PowerPoint renderer. The file opens only when an installed app, such as Google Slides, Microsoft PowerPoint, or DeckView, handles the .pptx file type."),
            ("Does opening a .pptx in Google Slides change the original file?",
             "Google Slides creates a converted copy in Google Drive. The original .pptx on your phone stays as it was unless you export or overwrite it."),
            ("Which free app opens .pptx files on Android?",
             "Google Slides, Microsoft PowerPoint, and DeckView all open .pptx files for free. DeckView is a viewer with no account and no upload, while Slides and PowerPoint are better if you need to edit."),
            ("Why does my .pptx open as a ZIP file?",
             "A .pptx is technically a ZIP package of XML files, and some file managers open it as an archive. Use Open with and choose a presentation app instead."),
            ("Can I open a .pptx from WhatsApp?",
             "Save the document to Downloads first, then open it with DeckView or another presentation app. Opening directly from the chat can fail because the temporary file is not always readable."),
        ],
    },
    # ------------------------------------------------------------------ 2
    {
        "slug": "pptx-wont-open-android",
        "title": "PPTX Won't Open on Android? 9 Fixes That Work",
        "desc": "PowerPoint file won't open on Android? Fix the wrong format, a corrupt download, password protection, a missing viewer app, and cloud-only files in minutes.",
        "h1": "PPTX won't open on Android? Work through these 9 fixes",
        "standfirst": "A deck that opens on a laptop but not on your phone is almost always one of nine fixable problems. Work down the list; most people solve it at step 1 or step 3.",
        "answer": "Check the extension first: if the file ends in .ppt rather than .pptx, convert it to .pptx. If the extension is correct, make sure the file is fully downloaded, then use Open with to pick a viewer such as DeckView. Password-protected and corrupt files need a fresh copy from the sender.",
        "toc": [
            ("fix-1", "1. Check the extension"),
            ("fix-2", "2. Download the file first"),
            ("fix-3", "3. Choose the app with Open with"),
            ("fix-4", "4. Install a viewer"),
            ("fix-5", "5. Rule out a corrupt file"),
            ("fix-6", "6. Remove password protection"),
            ("fix-7", "7. Move the file somewhere readable"),
            ("fix-8", "8. Give a large deck time"),
            ("fix-9", "9. Expect animations to differ"),
            ("looks-wrong", "If it opens but looks wrong"),
            ("faq", "Frequently asked questions"),
        ],
        "body": """
<p>A .pptx file is a container of XML parts, images, fonts, and relationships. Android needs a capable app to unpack and draw it. When that chain breaks, the symptom is usually one of these: nothing happens when you tap, Android says "No app found", the app crashes, or the deck opens blank.</p>
<p>Start with the extension. It is the most common cause and the fastest to check.</p>

<h2 id="fix-1">1. Check that the extension is really .pptx</h2>
<p>PowerPoint has used two formats: <code>.ppt</code> from 1997 to 2003, and <code>.pptx</code> from 2007 onward. Many lightweight Android viewers, including DeckView, open only the newer .pptx format.</p>
<p>Open your file manager and look at the full file name. On Windows, enable "File name extensions" in Explorer's View menu so the real extension is visible. If the file ends in <code>.ppt</code>, open it in PowerPoint or Google Slides and use <strong>Save As</strong> to create a <code>.pptx</code> copy. <a href="/deckview/pptx-vs-ppt/">More on the two formats &rarr;</a></p>

<h2 id="fix-2">2. Download the file before opening it</h2>
<p>Google Drive and OneDrive can show a file that is only a placeholder until you tap it. If the phone is offline, or the placeholder is incomplete, the viewer receives a zero-byte or partial file.</p>
<ul>
  <li><strong>Google Drive:</strong> long-press the file and choose <strong>Make available offline</strong>, or tap the download arrow.</li>
  <li><strong>OneDrive:</strong> tap the file's menu and choose <strong>Keep on this device</strong>.</li>
  <li><strong>Email or chat:</strong> tap the attachment and wait for the download to finish before opening it.</li>
</ul>

<h2 id="fix-3">3. Choose the app with Open with</h2>
<p>Android may have no default app for .pptx, or a default that cannot render the file. Long-press the file in Files, tap <strong>Open with</strong>, and pick the app you want. If you previously set a default and want to change it, open Settings &rarr; Apps &rarr; the app &rarr; <strong>Open by default</strong> &rarr; <strong>Clear defaults</strong>.</p>

<h2 id="fix-4">4. Install a viewer if Android says "No app found"</h2>
<p>This message means no installed app claims the .pptx type. Install one of the three common options:</p>
<ul>
  <li><strong>Google Slides</strong> - free, needs a Google account, converts the file in Drive.</li>
  <li><strong>Microsoft PowerPoint</strong> - free to view, needs a Microsoft account.</li>
  <li><strong>DeckView</strong> - free, no account, opens the file locally and presents it in landscape. <a href="/deckview/open-pptx-on-android/">Step-by-step for all three &rarr;</a></li>
</ul>

<h2 id="fix-5">5. Rule out a corrupt file</h2>
<p>If one deck fails while others open, the file is the problem. Check three things:</p>
<ul>
  <li><strong>File size:</strong> a 0 KB file is an empty or failed download. Download it again.</li>
  <li><strong>Another file:</strong> open a different .pptx in the same app. If that works, the app is fine.</li>
  <li><strong>Another device:</strong> try the file on a laptop or ask the sender to re-export it. PowerPoint can repair some damaged files on desktop.</li>
</ul>

<h2 id="fix-6">6. Remove password protection</h2>
<p>An encrypted .pptx cannot be opened by most mobile viewers, including DeckView and Google Slides. Ask the sender for an unprotected copy, or open the file in desktop PowerPoint, choose <strong>File &rarr; Info &rarr; Protect Presentation</strong>, and clear the password before sending it to your phone.</p>

<h2 id="fix-7">7. Move the file somewhere Android can read</h2>
<p>Since Android 11, apps cannot freely browse every folder. Files inside <code>Android/data</code> or another app's private directory may be invisible to a viewer.</p>
<p>Copy the deck to <strong>Downloads</strong> or <strong>Documents</strong>, then import it from there. If you use DeckView, the Import button opens Android's system file picker, which can read Downloads, Drive, OneDrive, Dropbox, and other providers safely.</p>

<h2 id="fix-8">8. Give a very large deck time, and some memory</h2>
<p>A 100-slide deck full of high-resolution images can be 50-100 MB. The first open has to unpack and render it, which can take several seconds. Close memory-heavy apps, keep the phone plugged in if the battery is low, and let the first slide finish rendering before you swipe.</p>

<h2 id="fix-9">9. Expect animations, video, and unusual fonts to differ</h2>
<p>If the deck opens but a transition, an embedded video, or a custom font looks different, the file is not broken. Most mobile viewers show slides in their final layout and do not replay PowerPoint animations. Fonts that are not installed on the phone are substituted, which can shift a line of text.</p>

<h2 id="looks-wrong">If it opens but looks wrong</h2>
<p>Compare the same slide on a desktop. If the desktop looks right and the phone does not, the app's renderer is missing a feature. If both look the same, the deck itself is laid out that way. DeckView renders text, shapes, images, tables, charts, and theme colours; it does not play animations or video.</p>
<div class="callout">
  <p><strong>Still stuck?</strong> Email <a href="mailto:moodesigner.99@gmail.com">moodesigner.99@gmail.com</a> with the Android version, the app version, and a description of the slide that fails. A sample of the deck helps, but remove anything confidential first.</p>
</div>
""",
        "faqs": [
            ("Why does Android say \"No app found to open this file\"?",
             "No installed app has registered for the .pptx file type. Install a presentation app such as DeckView, Google Slides, or Microsoft PowerPoint, then try Open with again."),
            ("Can DeckView open a password-protected PPTX?",
             "No. Encrypted presentations need an unprotected copy. Open the file in desktop PowerPoint, remove the password from File > Info > Protect Presentation, and send the copy to your phone."),
            ("Why is my PPTX file 0 KB?",
             "The download did not finish, or the cloud file is only a placeholder. Download the file again and make it available offline before opening it."),
            ("Is a PPTX file a ZIP file?",
             "Yes, technically. A .pptx is a ZIP package containing XML parts, images, and relationships. Some file managers open it as an archive, so use Open with to choose a presentation app."),
            ("Why do animations not play on Android?",
             "Many mobile viewers, including DeckView, render each slide in its final layout and skip PowerPoint animations and transitions. Microsoft PowerPoint is the app most likely to replay them."),
        ],
    },
    # ------------------------------------------------------------------ 3
    {
        "slug": "view-powerpoint-without-office",
        "title": "View PowerPoint on Android Without Microsoft Office",
        "desc": "No Microsoft 365? See how to view .pptx slides on Android with Google Slides, free offline viewers, and what each option does with your files.",
        "h1": "How to view PowerPoint files on Android without Microsoft Office",
        "standfirst": "You do not need a Microsoft 365 subscription to look at a PowerPoint file. You do need an app that understands the format, and the options differ in what they do with your file.",
        "answer": "To view a .pptx on Android without Microsoft Office, use Google Slides (needs a Google account and uploads the file), a browser preview in Google Drive or OneDrive (needs internet), or a dedicated offline viewer such as DeckView (no account, no upload).",
        "toc": [
            ("viewing-vs-editing", "Viewing is not editing"),
            ("google-slides", "Google Slides"),
            ("cloud-preview", "Drive and OneDrive preview"),
            ("offline-viewer", "An offline viewer"),
            ("other-suites", "Other office suites"),
            ("compare", "Side by side"),
            ("privacy", "What happens to your file"),
            ("faq", "Frequently asked questions"),
        ],
        "body": """
<h2 id="viewing-vs-editing">Viewing is not editing</h2>
<p>Most people who search for "PowerPoint without Office" only need to read a deck: a proposal a client sent, lecture slides, a report from a colleague. Viewing is a much smaller job than editing, and it should not require a subscription, an account, or a 300 MB office suite.</p>
<p>The options below all display .pptx slides. They differ in whether they upload the file, whether they need an account, and whether they work offline.</p>

<h2 id="google-slides">Google Slides: free, familiar, cloud-based</h2>
<p>Google Slides is the default answer for many Android users. It is free with a Google account and opens .pptx files by converting them into Google Slides format.</p>
<ul>
  <li><strong>How:</strong> install Google Slides, tap the .pptx in Files, choose <strong>Open with &rarr; Slides</strong>, and wait for the import.</li>
  <li><strong>Good for:</strong> editing, comments, sharing a link, and picking the deck up on another device.</li>
  <li><strong>Trade-off:</strong> the file is uploaded to Google Drive, the first open needs internet, and complex layouts can shift slightly.</li>
</ul>

<h2 id="cloud-preview">Drive and OneDrive preview: view without converting</h2>
<p>If the deck is already in Google Drive or OneDrive, you can preview it in the browser or the cloud app without converting it. This is the lightest option when you only need to check a few slides.</p>
<ul>
  <li><strong>Good for:</strong> a quick look at a file you already store in the cloud.</li>
  <li><strong>Trade-off:</strong> needs an internet connection and a cloud account, and the preview interface is not built for presenting in a room.</li>
</ul>

<h2 id="offline-viewer">An offline viewer: DeckView</h2>
<p>DeckView is a free Android app that does one thing: open .pptx files and present them. It does not need a Microsoft or Google account, and it does not upload the deck.</p>
<ol>
  <li>Install DeckView from Google Play (Android 7.0 or newer).</li>
  <li>Tap <strong>Import</strong> and choose the .pptx with Android's file picker.</li>
  <li>Open it from the library, rotate to landscape, and present with swipe, the slide rail, zoom, and fullscreen.</li>
</ol>
<figure class="fig">
  <img src="/assets/deckview/viewer-fullscreen.webp" width="1200" height="540" alt="A PowerPoint slide displayed fullscreen in DeckView with no toolbars visible" loading="lazy" decoding="async" />
  <figcaption>A deck opened in DeckView without an account, a subscription, or an upload.</figcaption>
</figure>
<p><strong>Good for:</strong> reading and presenting decks you were sent, especially offline or when the content is confidential.</p>
<p><strong>Trade-off:</strong> it is a viewer. It cannot edit, create, or convert files, and it does not replay animations.</p>

<h2 id="other-suites">Other office suites</h2>
<p>WPS Office and OfficeSuite are popular third-party suites that open .pptx files and include editing tools. They can be a good fit if you need occasional editing without Microsoft 365, but check the free tier: both use ads or subscriptions, and cloud features may upload your documents. Read the privacy policy before opening client material.</p>

<h2 id="compare">Side by side</h2>
<div class="table-wrap">
<table class="cmp">
  <thead><tr><th>&nbsp;</th><th>Google Slides</th><th>Drive / OneDrive preview</th><th>DeckView</th></tr></thead>
  <tbody>
    <tr><td>Account</td><td>Google</td><td>Google or Microsoft</td><td class="yes">None</td></tr>
    <tr><td>Uploads the deck</td><td>Yes, to Drive</td><td>Already in the cloud</td><td class="yes">No</td></tr>
    <tr><td>Works offline</td><td>With offline files</td><td class="no">No</td><td class="yes">Yes</td></tr>
    <tr><td>Edit slides</td><td class="yes">Yes</td><td class="no">No</td><td class="no">No</td></tr>
    <tr><td>Presentation view</td><td class="yes">Yes</td><td class="no">Basic</td><td class="yes">Yes</td></tr>
    <tr><td>Cost</td><td>Free</td><td>Free with cloud storage</td><td>Free, ads on the library only</td></tr>
  </tbody>
</table>
</div>

<h2 id="privacy">What happens to your file</h2>
<p>This is the part most comparisons skip. Opening a deck in Google Slides means the file leaves your phone and is stored in Google Drive. OneDrive preview means it is stored in Microsoft's cloud. A desktop converter or an online "pptx to pdf" site means it is uploaded to a third party you probably do not know.</p>
<p>DeckView opens the file through Android's Storage Access Framework, copies it into private app storage, and renders it on the device. The only network traffic is advertising and the consent message on the library screen. If the deck is confidential, that difference matters more than any feature list.</p>
<div class="callout">
  <p><strong>Rule of thumb:</strong> edit in the cloud, present from the device. If you need to change the slides, use Slides or PowerPoint. If you need to show them, an offline viewer is faster and keeps the file where it belongs.</p>
</div>
""",
        "faqs": [
            ("Can I view a PPTX on Android without Microsoft Office?",
             "Yes. Google Slides, the PowerPoint mobile app's free viewing mode, cloud previews in Drive or OneDrive, and offline viewers such as DeckView all display .pptx files without a Microsoft 365 subscription."),
            ("Is Google Slides free for viewing PowerPoint files?",
             "Yes, Google Slides is free with a Google account. Opening a .pptx converts it to a Google Slides file stored in Google Drive."),
            ("Do I need internet to view a PowerPoint on my phone?",
             "Not with an offline viewer. Cloud options such as Google Slides, Drive preview, and OneDrive need a connection, at least for the first import."),
            ("What is the lightest way to open a PPTX on Android?",
             "A dedicated viewer such as DeckView. It has no account, no cloud conversion, and no office suite to install, and it opens the file directly from Android's file picker."),
            ("Will the slides look exactly like the original?",
             "Simple decks usually do. Complex decks can shift when fonts are missing or when a viewer does not support a specific effect. Microsoft PowerPoint has the highest fidelity; dedicated viewers are close for standard text, shapes, images, tables, and charts."),
        ],
    },
    # ------------------------------------------------------------------ 4
    {
        "slug": "present-pptx-from-phone",
        "title": "How to Present a PowerPoint From Your Android Phone",
        "desc": "Present a .pptx deck from your Android phone without a laptop: landscape mode, fullscreen, slide rail, zoom, and a pre-meeting checklist.",
        "h1": "How to present a PowerPoint from your Android phone",
        "standfirst": "A phone is a legitimate presentation machine: it is already in your pocket, it has the deck, and it can fill a screen. The difference between a smooth talk and a fumbled one is what you set up before you walk in.",
        "answer": "Open the deck in DeckView, turn the phone to landscape, and tap the fullscreen button. Swipe or use the slide rail to change slides, pinch to zoom into a chart, and double-tap to fit the slide again. No laptop, account, or internet connection is required.",
        "toc": [
            ("checklist", "The five-minute checklist"),
            ("present", "Presenting the deck"),
            ("questions", "Handling questions"),
            ("bigger-screen", "Phone, TV, or projector"),
            ("fails", "If the deck won't open"),
            ("faq", "Frequently asked questions"),
        ],
        "body": """
<h2 id="checklist">The five-minute checklist</h2>
<p>Do this before the meeting starts, not while people are watching.</p>
<ul>
  <li><strong>Download the deck to the phone.</strong> A cloud placeholder will not open on a weak venue Wi-Fi.</li>
  <li><strong>Open it once.</strong> Rendering the first slide caches the thumbnails and confirms the file is valid.</li>
  <li><strong>Check the risky slides.</strong> Tables, charts, and anything with unusual fonts are the first to shift. Look at them on the phone, not on your laptop.</li>
  <li><strong>Charge and brighten.</strong> Start above 50%, and raise the screen brightness before you begin.</li>
  <li><strong>Silence interruptions.</strong> Turn on Do Not Disturb and close apps that can pop a notification over the slide.</li>
  <li><strong>Unlock rotation.</strong> If your phone's rotation lock is on, the viewer cannot switch to landscape.</li>
  <li><strong>Know your slide numbers.</strong> Write down the two or three slides you expect to jump to.</li>
</ul>

<h2 id="present">Presenting the deck</h2>
<ol>
  <li>Open the deck in DeckView and rotate the phone to landscape. The viewer locks to landscape so a small tilt does not flip the slide.</li>
  <li>Tap the fullscreen control. The header, buttons, and slide rail disappear, and the slide fills the screen.</li>
  <li><strong>Swipe</strong> left or right to move one slide, or use the previous and next buttons when they are visible.</li>
  <li>Open the <strong>slide rail</strong> to see every thumbnail and tap the slide you want. This is the fastest way to jump during questions.</li>
  <li><strong>Pinch</strong> to zoom into a table or a chart, drag to pan, and <strong>double-tap</strong> to return to fit-to-screen.</li>
</ol>
<figure class="fig">
  <img src="/assets/deckview/viewer-zoom.webp" width="1200" height="540" alt="A slide zoomed in on a pricing table in DeckView, with the surrounding slide cropped" loading="lazy" decoding="async" />
  <figcaption>Zoom keeps the slide's real detail instead of upscaling a thumbnail.</figcaption>
</figure>
<p>If you close the deck and reopen it later, DeckView returns to the last slide you viewed, so a pause in the meeting does not cost you your place.</p>

<h2 id="questions">Handling questions</h2>
<p>The rail is the feature that makes a phone presentation feel deliberate. When someone asks about the budget, open the rail, tap the pricing slide, answer, then tap the slide you left. You do not have to swipe through eight slides while the room waits.</p>
<p>For a number nobody can read from the back of the room, zoom in on it and leave it on screen while you talk. Double-tap when you are done. Avoid pinch-zooming on a slide you are still discussing if the text reflows off-screen; it is easy to lose the frame.</p>

<h2 id="bigger-screen">Phone, TV, or projector</h2>
<p>DeckView does not include Chromecast or AirPlay in this release, so it will not push the deck to a TV by itself. Your options are:</p>
<ul>
  <li><strong>Present on the phone.</strong> A 6-inch screen is fine for two or three people and perfectly readable for a one-to-one client meeting.</li>
  <li><strong>Use wired video out, if your phone supports it.</strong> A USB-C to HDMI adapter can mirror the screen to a projector or TV. Not every phone supports video over USB-C, so test the adapter before the meeting.</li>
  <li><strong>Use a tablet.</strong> The same app and the same deck, with a larger screen and no cable.</li>
</ul>
<div class="callout callout-warn">
  <p><strong>Test before you rely on it.</strong> Adapters, venue HDMI cables, and projector resolutions fail at the worst moment. Connect once in the room, confirm the slide is visible, then start.</p>
</div>

<h2 id="fails">If the deck won't open</h2>
<p>Most failures are a wrong extension, an unfinished download, or a password-protected file. <a href="/deckview/pptx-wont-open-android/">The nine-fix troubleshooting guide</a> walks through each one, and <a href="/deckview/offline-pptx-viewer/">offline viewing</a> explains why a local copy is more reliable in a meeting room.</p>
""",
        "faqs": [
            ("Can I connect my Android phone to a projector to present PowerPoint?",
             "Only if your phone supports wired video output over USB-C, using a USB-C to HDMI adapter. DeckView does not include casting, so it cannot send the deck to a Chromecast or TV over Wi-Fi."),
            ("How do I hide the controls while presenting?",
             "Tap the fullscreen control in DeckView. The interface disappears and the slide fills the screen; tap once to bring the controls back."),
            ("Can I present a PowerPoint without internet?",
             "Yes. Import the deck while you have a connection, then present offline. DeckView renders slides locally and does not need the network."),
            ("Does DeckView remember which slide I was on?",
             "Yes. Reopening a deck returns to the last slide you viewed, so you can stop for questions and resume where you left off."),
            ("Can I use a Bluetooth clicker with DeckView?",
             "DeckView is built around touch: swipe, the on-screen buttons, the slide rail, and pinch-to-zoom. A clicker that only sends keyboard events is not the intended control method, so test it before relying on one."),
        ],
    },
    # ------------------------------------------------------------------ 5
    {
        "slug": "offline-pptx-viewer",
        "title": "Offline PPTX Viewer for Android - No Upload, No Account",
        "desc": "Open .pptx files with no internet. DeckView renders slides on your phone, keeps decks in private app storage, and never uploads them. How it works.",
        "h1": "An offline PPTX viewer that never uploads your slides",
        "standfirst": "Most PowerPoint viewers assume a connection. DeckView does not: the file is parsed and drawn on the phone, so the deck you imported this morning still opens in airplane mode tonight.",
        "answer": "DeckView is an offline PPTX viewer. It copies the file into private app storage and renders each slide locally, so opening, zooming, and presenting work with no internet. Only ads and the consent message use the network.",
        "toc": [
            ("why", "Why offline matters"),
            ("how", "How local rendering works"),
            ("stored", "What is stored on the phone"),
            ("internet", "What still uses the internet"),
            ("verify", "Test it in airplane mode"),
            ("permissions", "Permissions and file access"),
            ("compare", "Offline vs cloud viewers"),
            ("faq", "Frequently asked questions"),
        ],
        "body": """
<h2 id="why">Why offline matters</h2>
<p>Presentations are rarely opened in ideal conditions. You open them on a train, in a client's basement meeting room, at a conference where the Wi-Fi asks for a password nobody has, or on a phone with one bar of signal. A viewer that needs to fetch or convert the file first is a viewer that can fail at the worst moment.</p>
<p>Privacy is the other half. A pitch deck, a legal document, or an internal report can be sensitive before it is public. Uploading it to a conversion service to read it on a phone is a poor trade.</p>

<h2 id="how">How local rendering works</h2>
<p>DeckView does not send the presentation anywhere. The pipeline is short:</p>
<ol>
  <li>You pick the .pptx with Android's system file picker (the Storage Access Framework). The app receives read access to that one file, not to your storage.</li>
  <li>DeckView copies the file into its own private storage, so it opens quickly next time even if the original is moved or deleted.</li>
  <li>The app parses the Office Open XML package: slides, text runs, shapes, images, tables, charts, theme colours, and relationships.</li>
  <li>Each slide is drawn natively on the device at the size of the screen, which is why zooming in keeps the real detail instead of magnifying a preview image.</li>
</ol>
<p>There is no server round trip, no conversion queue, and no account. The same engine draws the thumbnails, the slide rail, and the fullscreen view.</p>

<h2 id="stored">What is stored on the phone</h2>
<ul>
  <li><strong>The imported deck</strong> - a private copy in the app's storage, used for rendering.</li>
  <li><strong>Thumbnails</strong> - cached slide images for the library and the rail.</li>
  <li><strong>Library data</strong> - file name, slide count, size, and the last slide you viewed.</li>
</ul>
<p>None of this is uploaded. Removing a deck from the library deletes DeckView's copy but leaves your original file untouched. Clearing app data or uninstalling the app removes everything DeckView stored.</p>

<h2 id="internet">What still uses the internet</h2>
<p>DeckView is free and supported by advertising, so two things can use the network:</p>
<ul>
  <li><strong>Ads on the library screen.</strong> They never appear inside the viewer, over a slide, or between slides.</li>
  <li><strong>The consent message.</strong> Where required, Google's User Messaging Platform asks for ad consent the first time. You can change the choice later in Settings.</li>
</ul>
<p>If the phone is offline, viewing and presenting continue to work. The app does not include its own analytics or crash-reporting SDK, and it does not send file names or slide content anywhere.</p>

<h2 id="verify">Test it in airplane mode</h2>
<p>You do not have to take this on trust. Run the test yourself:</p>
<ol>
  <li>Import a .pptx while connected, and open it once so the thumbnails render.</li>
  <li>Turn on airplane mode.</li>
  <li>Open the deck from the library, swipe through a few slides, zoom in, and enter fullscreen.</li>
</ol>
<p>Everything except the ads continues to work. That is the practical definition of an offline viewer.</p>
<figure class="fig">
  <img src="/assets/deckview/library.webp" width="540" height="1200" alt="DeckView library with imported decks stored locally on the phone" loading="lazy" decoding="async" />
  <figcaption>Imported decks live in the library and open without a connection.</figcaption>
</figure>

<h2 id="permissions">Permissions and file access</h2>
<p>DeckView uses Android's Storage Access Framework instead of broad storage permission. You choose the file, Android grants access to that file, and the app copies it. It does not scan your Downloads folder, your photos, or other apps' data.</p>
<p>If a deck lives in a folder Android restricts, copy it to Downloads or Documents first. <a href="/deckview/pptx-wont-open-android/">The troubleshooting guide</a> covers this case.</p>

<h2 id="compare">Offline vs cloud viewers</h2>
<div class="table-wrap">
<table class="cmp">
  <thead><tr><th>&nbsp;</th><th>DeckView</th><th>Google Slides</th><th>Online converter</th></tr></thead>
  <tbody>
    <tr><td>Uploads the deck</td><td class="yes">No</td><td>Yes, to Drive</td><td class="no">Yes</td></tr>
    <tr><td>Works in airplane mode</td><td class="yes">Yes</td><td>With offline files</td><td class="no">No</td></tr>
    <tr><td>Account required</td><td class="yes">No</td><td>Google account</td><td>Usually no</td></tr>
    <tr><td>Edits slides</td><td class="no">No</td><td class="yes">Yes</td><td class="no">No</td></tr>
    <tr><td>Keeps a local copy</td><td class="yes">Yes</td><td>Optional</td><td class="no">No</td></tr>
  </tbody>
</table>
</div>
""",
        "faqs": [
            ("Does DeckView work in airplane mode?",
             "Yes. After a deck is imported, opening, zooming, and presenting work with no connection. Ads and the consent message are the only online parts."),
            ("Does DeckView upload my PowerPoint files?",
             "No. Files are opened through Android's Storage Access Framework, copied into private app storage, and rendered on the device. Nothing is sent to HighSpeedStudios or a third-party server."),
            ("Where does DeckView store presentations?",
             "In the app's private storage on your phone, alongside cached thumbnails and the library database. Other apps cannot browse that folder, and uninstalling DeckView removes it."),
            ("Why does an offline viewer need internet at all?",
             "For advertising on the library screen and, where required, the Google consent message. Viewing and presenting do not depend on either."),
            ("How do I delete an imported deck?",
             "Remove it from the library; DeckView deletes its private copy but leaves your original file alone. Clearing app data or uninstalling removes all imported decks and thumbnails."),
        ],
    },
    # ------------------------------------------------------------------ 6
    {
        "slug": "pptx-vs-ppt",
        "title": "PPTX vs PPT: What's the Difference? How to Open Both",
        "desc": "PPTX is the modern XML PowerPoint format; PPT is the older binary one. What the difference means on Android, and how to open or convert each file type.",
        "h1": "PPTX vs PPT: what's the difference?",
        "standfirst": "The two extensions look similar and behave differently, especially on Android. One is a zipped XML package from 2007 onward; the other is a binary file from the 1990s.",
        "answer": "PPTX is the XML-based PowerPoint format introduced with Office 2007. PPT is the older binary format used by PowerPoint 97-2003. PPTX files are smaller, more robust, and supported by modern apps; PPT files often need converting before a lightweight Android viewer will open them.",
        "toc": [
            ("table", "The difference at a glance"),
            ("android", "Why it matters on Android"),
            ("tell", "How to tell which file you have"),
            ("convert", "How to convert PPT to PPTX"),
            ("faq", "Frequently asked questions"),
        ],
        "body": """
<h2 id="table">The difference at a glance</h2>
<div class="table-wrap">
<table class="cmp">
  <thead><tr><th>&nbsp;</th><th>PPTX</th><th>PPT</th></tr></thead>
  <tbody>
    <tr><td>Full name</td><td>Office Open XML Presentation</td><td>PowerPoint 97-2003 Presentation</td></tr>
    <tr><td>Introduced</td><td>Office 2007</td><td>PowerPoint 97</td></tr>
    <tr><td>Structure</td><td>ZIP package of XML parts, images, and relationships</td><td>Binary OLE compound file</td></tr>
    <tr><td>Typical size</td><td>Smaller for the same content</td><td>Larger</td></tr>
    <tr><td>MIME type</td><td><code>application/vnd.openxmlformats-officedocument.presentationml.presentation</code></td><td><code>application/vnd.ms-powerpoint</code></td></tr>
    <tr><td>Damage recovery</td><td>Better: individual parts can survive</td><td>Weaker: one corrupt stream can break the file</td></tr>
    <tr><td>Opened by</td><td>PowerPoint 2007+, Google Slides, Keynote, DeckView, most viewers</td><td>PowerPoint (all versions), fewer mobile viewers</td></tr>
  </tbody>
</table>
</div>

<h2 id="android">Why it matters on Android</h2>
<p>Android does not ship with a PowerPoint renderer, so every viewer implements its own parser. Supporting the old binary .ppt format is extra work, and many lightweight apps skip it. DeckView is one of them: it opens .pptx only.</p>
<p>That is not a defect in the file. A .ppt from 2003 is a perfectly valid presentation; it is just written in a format that modern mobile viewers often ignore. The fix is a one-time conversion to .pptx.</p>
<p>You can see the practical difference in <a href="/deckview/pptx-wont-open-android/">PPTX won't open on Android</a>: the first thing to check is always the extension.</p>

<h2 id="tell">How to tell which file you have</h2>
<ul>
  <li><strong>Look at the extension.</strong> On Windows, turn on File name extensions in Explorer's View menu. On Android, a file manager such as Files shows the full name.</li>
  <li><strong>Check the file's details.</strong> Android's file info often shows the MIME type. The long <code>openxmlformats</code> string means PPTX; <code>application/vnd.ms-powerpoint</code> means the legacy PPT.</li>
  <li><strong>Try a ZIP tool.</strong> A .pptx opens as an archive and contains folders such as <code>ppt/</code> and <code>_rels/</code>. A .ppt does not; it is a binary compound file.</li>
</ul>

<h2 id="convert">How to convert PPT to PPTX</h2>
<p>Any of these produces a modern .pptx copy:</p>
<ol>
  <li><strong>PowerPoint on desktop:</strong> open the .ppt, choose <strong>File &rarr; Save As</strong>, and select <strong>PowerPoint Presentation (*.pptx)</strong>.</li>
  <li><strong>Google Slides:</strong> upload the .ppt to Drive, open it with Google Slides, then choose <strong>File &rarr; Download &rarr; Microsoft PowerPoint (.pptx)</strong>.</li>
  <li><strong>LibreOffice Impress:</strong> open the file and use <strong>Save As &rarr; PowerPoint 2007-365 (.pptx)</strong>.</li>
</ol>
<div class="callout callout-warn">
  <p><strong>Be careful with free online converters.</strong> They upload your presentation to a server you do not control. For a client deck or anything confidential, convert it on your own device instead.</p>
</div>
<p>Converting the other way, from .pptx to .ppt, is possible in PowerPoint's Save As dialog, but there is rarely a reason to do it. The older format loses features and is less compatible with modern apps.</p>
""",
        "faqs": [
            ("Is PPTX newer than PPT?",
             "Yes. PPTX arrived with Microsoft Office 2007 as part of the Office Open XML standard. PPT is the binary format used by PowerPoint 97 through PowerPoint 2003."),
            ("Can PowerPoint open both PPT and PPTX?",
             "Yes. Every modern version of PowerPoint opens both formats. PowerPoint 2003 needs the free Compatibility Pack to open PPTX files."),
            ("Why won't my phone open a .ppt file?",
             "Many lightweight Android viewers only implement the newer PPTX format. Convert the file to .pptx on a computer or in Google Slides, then open the converted copy."),
            ("How do I convert a PPT file to PPTX for free?",
             "Use PowerPoint's Save As, Google Slides' download option, or LibreOffice Impress. All three produce a .pptx copy without a paid subscription."),
            ("Is it safe to use an online PPTX converter?",
             "It depends on the file. An online converter uploads your presentation to a third-party server. For confidential decks, convert locally with PowerPoint, Google Slides, or LibreOffice instead."),
        ],
    },
]
