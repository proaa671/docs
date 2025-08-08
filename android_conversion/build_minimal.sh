#!/bin/bash

echo "=== Starting ARMv7 APK Build Process ==="

# Copy the minimal spec to buildozer.spec
echo "Copying minimal buildozer spec..."
cp minimal_buildozer.spec buildozer.spec

# Clean previous builds
echo "Cleaning previous builds..."
rm -rf .buildozer bin
mkdir -p bin

# Install required packages
echo "Installing required packages..."
pip install --upgrade pip
pip install buildozer==1.4.0 cython==0.29.33 kivy==2.1.0 pillow

# Make sure Java is installed
echo "Checking Java installation..."
if ! command -v javac &> /dev/null; then
    echo "Java not found. Installing OpenJDK..."
    apt-get update && apt-get install -y openjdk-11-jdk
fi

# Make sure build tools are installed
echo "Installing build dependencies..."
apt-get update && apt-get install -y \
    python3-dev \
    build-essential \
    git \
    libsdl2-dev \
    libsdl2-image-dev \
    libsdl2-mixer-dev \
    libsdl2-ttf-dev \
    libportmidi-dev \
    libswscale-dev \
    libavformat-dev \
    libavcodec-dev \
    zlib1g-dev \
    cmake

# Build the APK with verbose output and specific architecture
echo "Building APK for ARMv7 architecture..."
buildozer -v android debug

# Check if the APK was built
if ls bin/hydraai-*-debug.apk 1> /dev/null 2>&1; then
    echo "=== APK built successfully! ==="
    ls -la bin/
    echo "The APK is ready for installation on ARMv7 devices."
else
    echo "=== APK build failed. ==="
    echo "Check the logs for errors. Try running with 'buildozer -v android debug' manually."
fi