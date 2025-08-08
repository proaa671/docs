#!/bin/bash

echo "=== Debugging Helper for Hydra AI Assistant on ARMv7 Devices ==="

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
    exit 1
fi

echo "Found $DEVICES connected device(s)"

# Clear logcat
echo "Clearing previous logs..."
adb logcat -c

# Start logcat with Python filter
echo "Starting logcat with Python filter..."
echo "Press Ctrl+C to stop logging"
echo "======== APP LOGS ========"
adb logcat *:S python:D

# This script will show logs from the Python app on the device