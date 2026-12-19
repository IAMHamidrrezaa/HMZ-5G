#!/usr/bin/env bash
# An optional APK launch test for a clean emulator, no telephony commands.
set -euo pipefail
adb wait-for-device
adb install -r dist/HMZ-5G-4.0.0.apk
adb shell am start -W -n ir.hmz.radio/.Main
for attempt in $(seq 1 12); do
  sleep 2
  adb shell pidof ir.hmz.radio > /dev/null
  adb shell uiautomator dump /sdcard/hmz-window.xml > /dev/null || continue
  adb exec-out cat /sdcard/hmz-window.xml > /tmp/hmz-window.xml
  if grep -Fq 'NR + LTE' /tmp/hmz-window.xml && grep -Fq 'LTE Only' /tmp/hmz-window.xml; then
    adb exec-out screencap -p > dist/home.png
    echo "Launch and initial WebView contents verified."
    exit 0
  fi
done
adb logcat -d -s AndroidRuntime chromium
exit 1
