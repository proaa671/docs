[app]

# (str) Title of your application
title = Hydra AI

# (str) Package name
package.name = hydraai

# (str) Package domain (needed for android/ios packaging)
package.domain = com.hydraai

# (str) Source code where the main.py live
source.dir = .

# (str) Main filename
source.filename = simple_main.py

# (list) Source files to include
source.include_exts = py,png,jpg,kv,atlas

# (str) Application versioning
version = 0.1

# (list) Application requirements
# Specify exact versions for better compatibility
requirements = python3==3.9.13,kivy==2.1.0,pillow

# (str) Presplash of the application
#presplash.filename = %(source.dir)s/data/presplash.png

# (str) Icon of the application
#icon.filename = %(source.dir)s/data/icon.png

# (list) Supported orientations
orientation = portrait

# (bool) Indicate if the application should be fullscreen or not
fullscreen = 0

# (list) Permissions
android.permissions = INTERNET,WRITE_EXTERNAL_STORAGE,READ_EXTERNAL_STORAGE

# (int) Target Android API, should be as high as possible.
android.api = 30

# (int) Minimum API your APK will support.
android.minapi = 21

# (int) Android NDK API to use
android.ndk_api = 21

# (str) Android NDK version to use
android.ndk = 23b

# (str) Android SDK version to use
android.sdk = 30

# (bool) Use --private data storage (True) or --dir public storage (False)
android.private_storage = True

# (str) Android logcat filters to use
android.logcat_filters = *:S python:D

# (list) The Android archs to build for
# Only build for armeabi-v7a to target ARMv7 devices
android.archs = armeabi-v7a

# (bool) Skip trying to update the Android sdk
# This will be false always
android.skip_update = False

# (bool) If True, then skip trying to update the Android sdk
# This will be true always
android.accept_sdk_license = True

[buildozer]
# (int) Log level (0 = error only, 1 = info, 2 = debug (with command output))
log_level = 2

# (int) Display warning if buildozer is run as root (0 = False, 1 = True)
warn_on_root = 0