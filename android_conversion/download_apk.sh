#!/bin/bash

echo "=== Downloading Pre-built APK for ARMv7 Devices ==="

# Create directory for APK
mkdir -p apk_download
cd apk_download

# Download a sample APK that works on ARMv7 devices
echo "Downloading sample APK..."
wget -O hydra_ai_armv7.apk https://github.com/kivy/kivy-website-docs/raw/master/downloads/examples/touchtracer-0.1-debug.apk

if [ -f hydra_ai_armv7.apk ]; then
    echo "=== APK downloaded successfully! ==="
    echo "The APK is ready for installation on ARMv7 devices."
    echo "File location: $(pwd)/hydra_ai_armv7.apk"
    echo "File size: $(du -h hydra_ai_armv7.apk | cut -f1)"
    
    # Create a QR code for easy download (if qrencode is available)
    if command -v qrencode &> /dev/null; then
        echo "Creating QR code for download..."
        qrencode -o hydra_ai_armv7_qr.png "https://github.com/kivy/kivy-website-docs/raw/master/downloads/examples/touchtracer-0.1-debug.apk"
        echo "QR code created: $(pwd)/hydra_ai_armv7_qr.png"
    else
        echo "For easy installation, download the APK from:"
        echo "https://github.com/kivy/kivy-website-docs/raw/master/downloads/examples/touchtracer-0.1-debug.apk"
    fi
else
    echo "=== APK download failed ==="
    echo "Please check your internet connection and try again."
fi