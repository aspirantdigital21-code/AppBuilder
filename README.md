# TECHWADH V14 — standalone Android development snapshot

Not an APK, not a release. V13.3 source is included byte-for-byte (`app/src/main/python/techwadh_core.py`). `android_runtime.py` hosts it inside a private session, and `MainActivity.java` uses embedded Chaquopy and an origin-scoped WebView export channel. Normal usage is intended not to require Termux or a separate browser; not yet proven on Android.

Build: AGP 8.7.3, Gradle 8.9, JDK 17, Chaquopy 17.0.0, Python 3.13, SDK 35, min 24, arm64-v8a and x86_64. Gradle wrapper not included (not available in this environment); CI installs pinned Gradle. First build is debug-signed and not suitable for stable upgrades. No signing secret supplied. Gradle dependencies are resolved in the runner, never Termux. Docs: https://chaquo.com/chaquopy/doc/current/versions.html and https://developer.android.com/build/releases/agp-8-7-0-release-notes .

## Zero-cost gate
The workflow accepts either an unpacked Git repo or a root `TECHWADH_V14_SOURCE.zip`. It does not allocate a runner on a push unless repository variable `TECHWADH_V14_FREE_CI_APPROVED=true` has explicitly been set after quota verification. Prefer manually dispatching once after confirming free minutes/storage and no paid overage; keep push opt-in unset. Standard Ubuntu runner, 20 min timeout, 3-day artifact retention, no paid services. Actual GitHub account quota cannot be confirmed by the available connector. No secrets or provider calls in CI. Free API providers require verified free/billing-off account configuration in the app.

## Migration
Keep old Termux files untouched. Export Data Vault JSON in V13.3, select it in V14's Data Vault import preview, check conflicts and then merge. Keys are intentionally not imported; re-enter them once in V14 Free API Center. Plaintext vault is inside Android app-private files; Android backup disabled. Do not clear app data or uninstall to update. Stable signing needs separate setup. If loopback port changes, browser local storage may not be available under the new origin. Backup before changes.

## Limits
See docs/FEATURE_TEST_MATRIX.md and docs/LOCAL_TEST_LOG.txt. FFmpeg and optional hardware bridge deliberately unavailable. Android file chooser, exports, runtime UI and live providers require testing. The original source is supplied by the user; no new redistribution license is asserted. External dependency licenses and provider/media licensing must be checked before public distribution. No APK currently built.
