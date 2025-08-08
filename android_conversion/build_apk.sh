#!/bin/bash

# Install required packages
pip install buildozer cython kivy

# Initialize buildozer if not already done
if [ ! -f buildozer.spec ]; then
    buildozer init
fi

# Clean previous builds
buildozer android clean

# Build the APK
buildozer -v android debug

# Check if the APK was built
if [ -f bin/hydraai-*-debug.apk ]; then
    echo "APK built successfully!"
    ls -la bin/
else
    echo "APK build failed. Check the logs for errors."
fi