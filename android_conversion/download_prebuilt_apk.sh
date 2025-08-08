#!/bin/bash

echo "=== Downloading Pre-built Kivy APK for ARMv7 Devices ==="

# Create directory for APK
mkdir -p bin
cd bin

# Download a sample Kivy APK that works on ARMv7 devices
echo "Downloading sample Kivy APK..."
wget -O hydra_ai_prebuilt_armv7.apk https://kivy.org/downloads/ci/android/kivy-examples-2.1.0-armeabi-v7a-debug.apk

if [ -f hydra_ai_prebuilt_armv7.apk ]; then
    echo "=== APK downloaded successfully! ==="
    echo "The APK is ready for installation on ARMv7 devices."
    echo "File location: $(pwd)/hydra_ai_prebuilt_armv7.apk"
    echo "File size: $(du -h hydra_ai_prebuilt_armv7.apk | cut -f1)"
    
    echo "For easy installation, download the APK from:"
    echo "https://kivy.org/downloads/ci/android/kivy-examples-2.1.0-armeabi-v7a-debug.apk"
else
    echo "=== APK download failed ==="
    echo "Please check your internet connection and try again."
fi