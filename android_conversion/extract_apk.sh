#!/bin/bash

echo "=== APK Extraction Tool ==="

# Check if an APK file is provided
if [ $# -eq 0 ]; then
    echo "Usage: $0 <apk_file>"
    echo "Example: $0 bin/hydra_ai_full_armv7.apk"
    exit 1
fi

APK_FILE=$1

# Check if the APK file exists
if [ ! -f "$APK_FILE" ]; then
    echo "Error: APK file not found: $APK_FILE"
    exit 1
fi

# Create an extraction directory
EXTRACT_DIR="${APK_FILE%.apk}_extracted"
mkdir -p "$EXTRACT_DIR"

# Extract the APK (which is just a ZIP file)
echo "Extracting APK to $EXTRACT_DIR..."
unzip -q "$APK_FILE" -d "$EXTRACT_DIR"

# List the contents
echo "APK Contents:"
find "$EXTRACT_DIR" -type f | sort

echo "Extraction complete. You can examine the contents in $EXTRACT_DIR"