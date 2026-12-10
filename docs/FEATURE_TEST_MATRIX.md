# V14 development feature and verification matrix

| Requirement | Evidence / state |
|---|---|
| Full V13.3 backend | Original SHA-256 identical; routes imported, not reimplemented |
| Embedded Python, native WebView | Implementation supplied; Android compilation and launch not tested |
| App-private storage | Linux temp-directory runtime test; Android filesystem not tested |
| Persistent plaintext API vault | Dummy credential saved 0600, survives runtime restart; backup and usage do not contain it |
| Loopback session, host/origin/token | HTTP regression passed on Linux; Android WebView cookies and preview isolation not tested |
| Studio 15 templates and 16 components | Catalog checked, calculator design saved, HTML/website/PWA/Android source export bytes checked |
| Offline sample | API demo saved; calculator/game interaction on device not tested |
| Legacy UI and compact navigation | Source retained, V14 branding injected; JS syntax checked; desktop Chromium smoke blocked by administrator policy; Android viewport/keyboard/back/fullscreen not tested |
| Backup | Backup format and merge identical record tested; real V13.3 user backup not supplied |
| AI providers, free policy, token limits | Original functions retained, no-key and nonallowlisted model fail closed; Mocked MAX_TOKENS 32768→65536, 503 retry, 429 stop/cooldown, OpenRouter paid-price block tested; actual live provider calls not performed |
| Data/media connectors | Original implementation retained; no live connector test |
| Native file picker / save via SAF | Implemented; Android transfer, permissions and bytes not tested |
| FFmpeg | Explicitly unavailable, HTTP 501; no Termux package needed |
| AutoJs6/Shizuku/hardware bridge | Explicitly disabled, HTTP 501; native battery/hardware not implemented |
| APK signature, SHA, package, ABI | CI checks defined; not run |
| Stable update signing | Not configured; CI debug signing only, keys can change across builds |
| LocalStorage | Stable preferred port, fallback may change origin; generated preview retains existing sandbox limits |
| Device | POCO M6 5G Android 15 target; arm64-v8a selected, device ABI not independently checked |
| Security release acceptance | Not complete; no device/emulator security tests; source license/third-party attribution review pending |
