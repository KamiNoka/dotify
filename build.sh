#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
if [[ "$(uname -s)" != Darwin ]] || ! command -v xcrun >/dev/null; then
  echo 'Build requires macOS and Xcode with the iPhoneOS SDK.' >&2
  exit 1
fi
SDK=$(xcrun --sdk iphoneos --show-sdk-path)
BUILD_DIR="$PWD/build"
APP="$BUILD_DIR/Payload/PrivacyCaptureTest.app"
mkdir -p "$APP"
xcrun --sdk iphoneos clang -arch arm64 -isysroot "$SDK" \
  -miphoneos-version-min=15.0 -fobjc-arc -fmodules -O2 -Wall -Wextra \
  -Wno-unused-parameter -Wno-deprecated-declarations \
  -framework UIKit -framework Foundation -framework QuartzCore \
  Sources/main.m -o "$APP/PrivacyCaptureTest"
python3 - "$APP" <<'PY'
import plistlib, pathlib, sys
p = pathlib.Path(sys.argv[1])
info = dict(CFBundleExecutable='PrivacyCaptureTest', CFBundleIdentifier='app.local.privacycapturetest',
    CFBundleName='PrivacyCaptureTest', CFBundleDisplayName='Privacy Test', CFBundlePackageType='APPL',
    CFBundleVersion='1', CFBundleShortVersionString='0.1', MinimumOSVersion='15.0',
    LSRequiresIPhoneOS=True, UIDeviceFamily=[1], UILaunchScreen={},
    UISupportedInterfaceOrientations=['UIInterfaceOrientationPortrait'])
(p / 'Info.plist').write_bytes(plistlib.dumps(info))
PY
plutil -lint "$APP/Info.plist"
codesign --force --sign - "$APP"
codesign --verify "$APP"
file "$APP/PrivacyCaptureTest"
cd "$BUILD_DIR"
rm -f PrivacyCaptureTest-unsigned.ipa
zip -qr PrivacyCaptureTest-unsigned.ipa Payload
unzip -t PrivacyCaptureTest-unsigned.ipa
shasum -a 256 PrivacyCaptureTest-unsigned.ipa
