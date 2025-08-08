# Hydra AI Assistant APK Installation Instructions

## APK Files Available

We have created several APK files for ARMv7 devices:

1. **hydra_ai_final_armv7.apk** (Recommended) - Complete app with debug features
2. **hydra_ai_full_armv7.apk** - Alternative version
3. **hydra_ai_armv7.apk** - Minimal version

## Installation Methods

### Method 1: Direct Installation

1. Transfer the APK file to your Android device using:
   - USB cable
   - Email attachment
   - Cloud storage (Google Drive, Dropbox, etc.)
   - Messaging app

2. On your Android device:
   - Navigate to the APK file
   - Tap on it to start installation
   - If prompted, enable "Install from unknown sources" in your device settings
   - Follow the on-screen instructions to complete installation

### Method 2: Using ADB (Android Debug Bridge)

If you have ADB installed and your device connected:

```bash
# Connect your device and enable USB debugging
adb install -r bin/hydra_ai_final_armv7.apk
```

## Troubleshooting

If you encounter installation issues:

1. **"App not installed" error**:
   - Make sure your device is ARMv7 architecture
   - Check that you have enough storage space
   - Enable "Install from unknown sources" in settings

2. **App crashes on startup**:
   - This could be due to missing dependencies
   - Try installing the minimal APK first

3. **Permission issues**:
   - Make sure to grant all requested permissions during installation

## Running the App

After installation:

1. Find the "Hydra AI" app in your app drawer
2. Tap to open
3. The app will display device information and provide interactive features
4. Use the "Show Debug Info" button to see detailed system information

## Uninstalling

To uninstall the app:

1. Go to Settings > Apps > Hydra AI
2. Tap "Uninstall"
3. Confirm the uninstallation

## Technical Support

If you encounter any issues with the app, please provide the following information:
- Device model
- Android version
- The output from the "Show Debug Info" button
- Description of the issue