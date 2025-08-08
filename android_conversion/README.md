# Hydra AI Assistant - Android App for ARMv7 Devices

This project demonstrates how to convert a Python application to an Android APK specifically optimized for ARMv7 architecture devices using Kivy and Buildozer.

## Project Structure

- `simple_main.py`: The main Python file with a simple Kivy app optimized for ARMv7 devices
- `main.py` and `hydra.kv`: Alternative implementation using Kivy's KV language
- `minimal_buildozer.spec`: Optimized configuration for Buildozer targeting ARMv7 devices
- `build_minimal.sh`: Script to build the APK specifically for ARMv7 architecture
- `install_apk.sh`: Helper script to install the APK on a connected Android device
- `Dockerfile`: Docker configuration for building the APK in a container
- `docker_build.sh`: Script to build the APK using Docker

## Building the APK for ARMv7 Devices

### Step 1: Build the APK

```bash
sudo ./build_minimal.sh
```

This will build the APK using Buildozer directly on your system, specifically targeting ARMv7 architecture. The script:
- Installs all required dependencies
- Configures the build environment for ARMv7
- Builds the APK with debugging enabled
- Outputs the APK to the `bin/` directory

### Step 2: Install the APK on your ARMv7 Device

```bash
sudo ./install_apk.sh
```

This will:
- Check for connected Android devices
- Install the APK on your device
- Provide instructions for viewing logs

## Debugging the App

The app includes built-in debugging features:
- A "Show Debug Info" button that displays system information
- Detailed logging that can be viewed with `adb logcat *:S python:D`
- The app will show the device platform information on startup

## Requirements

- Python 3.9.x
- Kivy 2.1.0
- Buildozer 1.4.0
- Android SDK 30
- Android NDK 23b
- Java JDK 11
- An ARMv7 Android device with USB debugging enabled

## Troubleshooting

If you encounter issues:

1. **APK doesn't build**: 
   - Check that all dependencies are installed
   - Try running `buildozer -v android debug` manually to see detailed error messages

2. **APK doesn't install**:
   - Make sure your device is properly connected and USB debugging is enabled
   - Check that your device is using ARMv7 architecture
   - Try installing the APK manually by copying it to your device

3. **App crashes on startup**:
   - Check the logs using `adb logcat *:S python:D`
   - Make sure your device meets the minimum API level (21)

## Notes

- This APK is specifically built for ARMv7 architecture devices
- The app requires Android API level 21 or higher
- Building an APK can take a significant amount of time (30+ minutes), especially on the first run