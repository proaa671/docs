#!/bin/bash

echo "=== APK Installation Helper for ARMv7 Devices ==="

# Check if APK exists
if [ -f "bin/hydra_ai_complete_armv7.apk" ]; then
    APK_PATH="bin/hydra_ai_complete_armv7.apk"
elif [ -f "bin/hydra_ai_final_armv7.apk" ]; then
    APK_PATH="bin/hydra_ai_final_armv7.apk"
elif [ -f "bin/hydra_ai_full_armv7.apk" ]; then
    APK_PATH="bin/hydra_ai_full_armv7.apk"
elif [ -f "bin/hydra_ai_armv7.apk" ]; then
    APK_PATH="bin/hydra_ai_armv7.apk"
else
    echo "No APK found in bin/ directory. Build the APK first."
    echo "Run one of the following:"
    echo "  python3 create_complete_apk.py"
    echo "  python3 create_final_apk.py"
    exit 1
fi
echo "Found APK: $APK_PATH"

# Check if adb is installed
if ! command -v adb &> /dev/null; then
    echo "ADB not found. Installing Android Debug Bridge..."
    apt-get update && apt-get install -y android-tools-adb
fi

# Check for connected devices
echo "Checking for connected Android devices..."
DEVICES=$(adb devices | grep -v "List" | grep "device" | wc -l)

if [ "$DEVICES" -eq 0 ]; then
    echo "No Android devices connected. Please connect your ARMv7 device and enable USB debugging."
    echo "Manual installation instructions:"
    echo "1. Copy $APK_PATH to your Android device"
    echo "2. On your device, navigate to the APK file and tap to install"
    echo "3. You may need to enable 'Install from unknown sources' in your device settings"
    exit 1
fi

echo "Found $DEVICES connected device(s)"

# Install the APK
echo "Installing APK to device..."
adb install -r "$APK_PATH"

if [ $? -eq 0 ]; then
    echo "=== APK installed successfully! ==="
    echo "The app 'Hydra AI' should now be available on your device."
else
    echo "=== APK installation failed ==="
    echo "Try installing manually by copying the APK to your device."
fi

# Show app in logcat
echo "To view app logs, run: adb logcat *:S python:D"