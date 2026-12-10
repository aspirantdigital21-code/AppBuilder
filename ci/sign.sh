#!/usr/bin/env bash
set -euo pipefail
umask 077
: "${TW_SIGNING_P12:?Permanent signing secret missing}" "${TW_SIGNING_PASSWORD:?Permanent signing password missing}" "${TW_SIGNER_SHA256:?Expected signer fingerprint missing}"
[[ "$TW_SIGNER_SHA256" =~ ^[a-f0-9]{64}$ ]] || exit 1
KEY=$(mktemp); trap 'rm -f "$KEY"' EXIT
printf '%s' "$TW_SIGNING_P12" | base64 --decode > "$KEY"
unset TW_SIGNING_P12
BT="${ANDROID_HOME:?}/build-tools/35.0.0"
APK=delivery/TECHWADH-V14-release.apk
"$BT/zipalign" -P 16 -f 4 app/build/outputs/apk/release/app-release-unsigned.apk "$RUNNER_TEMP/tw-aligned.apk"
"$BT/apksigner" sign --ks "$KEY" --ks-type PKCS12 --ks-key-alias techwadh --ks-pass env:TW_SIGNING_PASSWORD --key-pass env:TW_SIGNING_PASSWORD --out "$APK" "$RUNNER_TEMP/tw-aligned.apk"
unset TW_SIGNING_PASSWORD
"$BT/apksigner" verify --verbose --print-certs "$APK" > "$RUNNER_TEMP/tw-signature.txt"
"$BT/aapt" dump badging "$APK" > "$RUNNER_TEMP/tw-badging.txt"
python ci/verify_apk.py
