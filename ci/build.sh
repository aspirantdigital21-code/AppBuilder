#!/usr/bin/env bash
set -euo pipefail
python -m unittest discover -s tests -v
python -m compileall -q app/src/main/python
# Standard GitHub-hosted runner only. No credentials are passed to the build.
sdkmanager 'platforms;android-35' 'build-tools;35.0.0'
gradle --no-daemon --console=plain :app:assembleDebug
mkdir -p delivery
cp app/build/outputs/apk/debug/app-debug.apk delivery/TECHWADH-V14-debug.apk
APK=delivery/TECHWADH-V14-debug.apk
BT="${ANDROID_HOME:?}/build-tools/35.0.0"
test -s "$APK"
"$BT/apksigner" verify --verbose --print-certs "$APK" > "$RUNNER_TEMP/tw-signature.txt"
"$BT/aapt" dump badging "$APK" > "$RUNNER_TEMP/tw-badging.txt"
python ci/verify_apk.py
