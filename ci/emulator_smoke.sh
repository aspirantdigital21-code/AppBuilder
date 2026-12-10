#!/usr/bin/env bash
set -euo pipefail
# Standard hosted Ubuntu with KVM; fail rather than claim test if unavailable.
test -e /dev/kvm
sudo chmod a+rw /dev/kvm
sdkmanager 'emulator' 'system-images;android-35;google_apis;x86_64'
echo no | avdmanager create avd -n tw35 -k 'system-images;android-35;google_apis;x86_64' --force
emulator -avd tw35 -no-window -no-audio -no-boot-anim -gpu swiftshader_indirect -no-snapshot -accel on > "$RUNNER_TEMP/tw-emulator.log" 2>&1 &
trap 'adb emu kill >/dev/null 2>&1 || true' EXIT
timeout 300 adb wait-for-device
for i in $(seq 1 60); do [[ "$(adb shell getprop sys.boot_completed | tr -d '\r')" == 1 ]] && break; sleep 5; done
[[ "$(adb shell getprop sys.boot_completed | tr -d '\r')" == 1 ]]
adb shell input keyevent 82
adb install delivery/TECHWADH-V14-release.apk
for attempt in 1 2; do
  adb shell am force-stop com.techwadh.studio
  adb shell am start -W -n com.techwadh.studio/.MainActivity
  good=false
  for i in $(seq 1 20); do
    sleep 3
    adb shell uiautomator dump /sdcard/tw-ui.xml >/dev/null 2>&1 || continue
    if adb shell cat /sdcard/tw-ui.xml | grep -q 'Touch feedback'; then good=true; break; fi
  done
  [[ "$good" == true ]]
  adb shell pidof com.techwadh.studio >/dev/null
done
python - <<'PY'
import json
from pathlib import Path
p=Path('delivery/verification.json');d=json.loads(p.read_text());d['emulator_smoke']='PASS: Android 35 x86_64 install and two cold launches, trusted workspace UI visible';p.write_text(json.dumps(d,indent=2)+'\n')
PY
