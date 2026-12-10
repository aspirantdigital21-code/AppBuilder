#!/usr/bin/env bash
set -euo pipefail
python -m unittest discover -s tests -v
python -m compileall -q app/src/main/python
sdkmanager 'platforms;android-35' 'build-tools;35.0.0'
bash ci/build_ffmpeg.sh
gradle --no-daemon --console=plain :app:assembleRelease
mkdir -p delivery
# Unsigned APK is signed in a separate step, with no secrets in Gradle or dependencies.
test -s app/build/outputs/apk/release/app-release-unsigned.apk
