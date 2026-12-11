#!/usr/bin/env bash
set -euo pipefail
SDK="${ANDROID_HOME:?Android SDK missing}"
EMU="$SDK/emulator/emulator"
ADB="$SDK/platform-tools/adb"
LOG="${RUNNER_TEMP:?}/tw-emulator.log"
SERIAL=emulator-5554
IMAGE='system-images;android-35;google_apis;x86_64'
test -e /dev/kvm
sudo chmod a+rw /dev/kvm
# Install runner-side runtime libraries even for headless/no-audio QEMU.
sudo apt-get update -qq
sudo apt-get install -y --no-install-recommends libpulse0 libasound2t64 libnss3 libgl1 libegl1 libgbm1 libx11-6 libx11-xcb1 libxcb1 libxcb-cursor0 libxkbcommon-x11-0 libxcursor1 libxcomposite1 libxi6 libxtst6 libxdamage1 libxfixes3 libxrandr2 libglu1-mesa
sdkmanager 'emulator' "$IMAGE"
test -x "$EMU"
test -x "$ADB"
QEMU="$SDK/emulator/qemu/linux-x86_64/qemu-system-x86_64"
test -x "$QEMU"
# Check QEMU's shared-library dependencies before launching it.
deps=$(LD_LIBRARY_PATH="$SDK/emulator/lib64:$SDK/emulator/lib64/qt/lib${LD_LIBRARY_PATH:+:$LD_LIBRARY_PATH}" ldd "$QEMU")
if grep -F 'not found' <<< "$deps"; then
  echo "::error::Unresolved emulator runtime libraries"
  exit 127
fi
echo "QEMU runtime library check passed"
"$EMU" -version
"$EMU" -accel-check
"$ADB" version
# Give both tools an explicit, isolated AVD directory and named hardware profile.
export ANDROID_AVD_HOME="$RUNNER_TEMP/tw-avds"
mkdir -p "$ANDROID_AVD_HOME"
echo "::group::Available Android hardware profiles"
avdmanager list device
echo "::endgroup::"
echo "Creating AVD tw35 using pixel_5 (no custom hardware prompt)"
if ! timeout 120 avdmanager create avd --force --name tw35 --package "$IMAGE" --device pixel_5 --path "$ANDROID_AVD_HOME/tw35.avd" <<< no; then
  echo "::error::AVD creation command failed"
  avdmanager list avd || true
  ls -la "$ANDROID_AVD_HOME" || true
  exit 1
fi
echo "AVD creation command completed"
avdmanager list avd
avds=$("$EMU" -list-avds)
printf 'Emulator AVD list:\n%s\n' "$avds"
test -s "$ANDROID_AVD_HOME/tw35.avd/config.ini" || { echo "::error::AVD config missing"; exit 1; }
test -s "$ANDROID_AVD_HOME/tw35.ini" || { echo "::error::AVD registration missing"; exit 1; }
grep -Fxq tw35 <<< "$(printf '%s\n' "$avds" | tr -d '\r')" || { echo "::error::Emulator cannot discover tw35"; exit 1; }
echo "AVD configuration and discovery passed"
"$ADB" start-server
"$EMU" -avd tw35 -port 5554 -no-window -no-audio -no-boot-anim -gpu swiftshader -no-snapshot -accel on -verbose > "$LOG" 2>&1 </dev/null &
EMU_PID=$!
cleanup() {
  rc=$?
  trap - EXIT
  if (( rc != 0 )); then
    echo "::group::Emulator diagnostics"
    tail -n 180 "$LOG" || true
    timeout 10 "$ADB" devices -l || true
    timeout 15 "$ADB" -s "$SERIAL" logcat -d -t 200 || true
    echo "::endgroup::"
  fi
  timeout 10 "$ADB" -s "$SERIAL" emu kill >/dev/null 2>&1 || true
  kill "$EMU_PID" 2>/dev/null || true
  exit "$rc"
}
trap cleanup EXIT
booted=false
for i in $(seq 1 100); do
  if ! kill -0 "$EMU_PID" 2>/dev/null; then
    echo "::error::Emulator exited before Android booted"
    exit 1
  fi
  state=$(timeout 5 "$ADB" -s "$SERIAL" get-state 2>/dev/null || true)
  if [[ "$state" == device ]]; then
    prop=$(timeout 8 "$ADB" -s "$SERIAL" shell getprop sys.boot_completed 2>/dev/null | tr -d '\r' || true)
    if [[ "$prop" == 1 ]] && timeout 8 "$ADB" -s "$SERIAL" shell pm path android >/dev/null 2>&1; then
      booted=true
      break
    fi
  fi
  if (( i % 5 == 0 )); then echo "Boot poll $i/100: ${state:-not connected}"; fi
  sleep 5
done
[[ "$booted" == true ]] || { echo "::error::Emulator boot deadline exceeded"; exit 124; }
adb_device() { timeout 45 "$ADB" -s "$SERIAL" "$@"; }
adb_device shell input keyevent 82
adb_device install delivery/TECHWADH-V14-release.apk
for attempt in 1 2; do
  adb_device shell am force-stop com.techwadh.studio
  adb_device shell am start -W -n com.techwadh.studio/.MainActivity
  good=false
  for i in $(seq 1 20); do
    sleep 3
    adb_device shell uiautomator dump /sdcard/tw-ui.xml >/dev/null 2>&1 || continue
    ui=$(adb_device shell cat /sdcard/tw-ui.xml) || continue
    if grep -q 'Touch feedback' <<< "$ui" && grep -q 'Android Lab' <<< "$ui"; then good=true; break; fi
  done
  [[ "$good" == true ]] || { echo "::error::Workspace UI not detected on launch $attempt"; exit 1; }
  adb_device shell pidof com.techwadh.studio >/dev/null
done
# Exercise the native feedback settings on the actual emulator; sound audibility
# cannot be measured on a headless/no-audio runner.
adb_device shell uiautomator dump /sdcard/tw-ui.xml >/dev/null
adb_device shell cat /sdcard/tw-ui.xml > "$RUNNER_TEMP/tw-ui.xml"
coords=$(python - "$RUNNER_TEMP/tw-ui.xml" <<'PY'
import sys,re,xml.etree.ElementTree as E
root=E.parse(sys.argv[1]).getroot()
for n in root.iter('node'):
    if n.get('text')=='Touch feedback' or n.get('content-desc')=='Touch feedback':
        a,b,c,d=map(int,re.findall(r'\d+',n.get('bounds','')))
        if c>a and d>b:
            print((a+c)//2,(b+d)//2);break
else: raise SystemExit('Native feedback button not found')
PY
)
read -r x y <<< "$coords"
adb_device shell input tap "$x" "$y"
dialog=false
for i in $(seq 1 10); do
  sleep 2
  adb_device shell uiautomator dump /sdcard/tw-ui.xml >/dev/null 2>&1 || continue
  dialog_ui=$(adb_device shell cat /sdcard/tw-ui.xml) || continue
  if grep -qi 'test sound' <<< "$dialog_ui" && grep -qi 'media volume' <<< "$dialog_ui"; then dialog=true; break; fi
done
[[ "$dialog" == true ]] || { echo "::error::Native sound settings did not open"; exit 1; }
adb_device shell input keyevent 4
python - <<'PY'
import json
from pathlib import Path
p=Path('delivery/verification.json')
d=json.loads(p.read_text())
d['emulator_smoke']='PASS: Android 35 x86_64 install and two cold launches, trusted workspace UI and native feedback settings visible; acoustic playback requires physical device test'
p.write_text(json.dumps(d,indent=2)+'\n')
PY
