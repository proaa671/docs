# Hydra AI Assistant for ARMv7 Android Devices

This package contains multiple ways to run the Hydra AI Assistant on ARMv7 Android devices.

## Available Options

### Option 1: Using Kivy Launcher (Recommended)

This is the easiest method and doesn't require installing an APK directly.

1. Install [Kivy Launcher](https://play.google.com/store/apps/details?id=org.kivy.pygame) from Google Play Store
2. Download the `hydra_ai_kivy_launcher.zip` file
3. Extract the ZIP file to your Android device at: `/sdcard/kivy/hydraai/`
4. Open Kivy Launcher and select 'Hydra AI Assistant'

### Option 2: APK Files

1. **hydra_ai_complete_armv7.apk** - Complete app with all necessary components (Recommended)
2. **hydra_ai_final_armv7.apk** - Alternative version with debug features
3. **hydra_ai_full_armv7.apk** - Full APK with Python app included
4. **hydra_ai_armv7.apk** - Minimal version

## Installation Instructions

### Method 1: Direct Installation

1. Transfer the APK file to your Android device
2. On your device, navigate to the APK file and tap to install
3. You may need to enable "Install from unknown sources" in your device settings

### Method 2: Using ADB (Android Debug Bridge)

If you have ADB installed and your device connected:

```bash
# Connect your device and enable USB debugging
adb install -r bin/hydra_ai_full_armv7.apk
```

## Troubleshooting

If you encounter installation issues:

1. **"App not installed" error**:
   - Make sure your device is ARMv7 architecture
   - Check that you have enough storage space
   - Enable "Install from unknown sources" in settings

2. **App crashes on startup**:
   - This could be due to missing dependencies
   - Try installing the basic APK first

3. **Permission issues**:
   - Make sure to grant all requested permissions during installation

## Technical Details

- Target Architecture: ARMv7 (armeabi-v7a)
- Minimum Android API: 21 (Android 5.0 Lollipop)
- Target Android API: 30 (Android 11)
- Permissions: INTERNET, READ_EXTERNAL_STORAGE, WRITE_EXTERNAL_STORAGE

## Creating Your Own APK

If you want to create your own APK:

1. Run the `create_complete_apk.py` script for a complete APK with all components
2. Run the `create_final_apk.py` script for an alternative version
3. Run the `create_kivy_launcher_app.py` script to create files for Kivy Launcher

```bash
python3 create_complete_apk.py
# or
python3 create_final_apk.py
# or
python3 create_kivy_launcher_app.py
```

The APK files will be created in the `bin/` directory.

## Testing on a Real Device

To test the app on a real ARMv7 Android device:

1. Transfer the APK or Kivy Launcher files to your device
2. Install and run the app
3. Use the "Show Debug Info" button to verify system information
4. If you encounter any issues, check for error logs in `/sdcard/hydra_error.log`

## Note

These APK files are for demonstration purposes and may not include all functionality of a full Kivy application. The Kivy Launcher method is the most reliable way to run the app on ARMv7 devices without a full build environment.