#!/bin/bash

echo "=== Creating APK using Buildozer ==="

# Install required packages
echo "Installing required packages..."
pip install buildozer
apt-get update && apt-get install -y \
    python3-pip \
    build-essential \
    git \
    python3 \
    python3-dev \
    ffmpeg \
    libsdl2-dev \
    libsdl2-image-dev \
    libsdl2-mixer-dev \
    libsdl2-ttf-dev \
    libportmidi-dev \
    libswscale-dev \
    libavformat-dev \
    libavcodec-dev \
    zlib1g-dev \
    libgstreamer1.0 \
    gstreamer1.0-plugins-base \
    gstreamer1.0-plugins-good

# Create a directory for the app
mkdir -p buildozer_app
cd buildozer_app

# Create a simple Python app
echo "Creating Python app..."
cat > main.py << 'EOF'
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
import platform
import os

class HydraApp(App):
    def build(self):
        layout = BoxLayout(orientation='vertical', padding=10, spacing=10)
        
        # Add a title label
        title = Label(
            text='Hydra AI Assistant (ARMv7)',
            font_size=24
        )
        layout.add_widget(title)
        
        # Add device info label
        self.device_info = Label(
            text='Device: ' + platform.platform(),
            font_size=14
        )
        layout.add_widget(self.device_info)
        
        # Add a button
        button = Button(
            text='Click Me',
            size_hint=(None, None),
            size=(200, 50),
            pos_hint={'center_x': 0.5}
        )
        button.bind(on_press=self.on_button_press)
        layout.add_widget(button)
        
        # Add a response label
        self.response_label = Label(
            text='Welcome to Hydra AI Assistant!',
            halign='center'
        )
        layout.add_widget(self.response_label)
        
        # Add debug button
        debug_button = Button(
            text='Show Debug Info',
            size_hint=(None, None),
            size=(200, 50),
            pos_hint={'center_x': 0.5}
        )
        debug_button.bind(on_press=self.show_debug_info)
        layout.add_widget(debug_button)
        
        return layout
    
    def on_button_press(self, instance):
        self.response_label.text = 'Button pressed! This is a simple Android app built with Python and Kivy, optimized for ARMv7 devices.'
    
    def show_debug_info(self, instance):
        debug_info = (
            f"Platform: {platform.platform()}\n"
            f"Python: {platform.python_version()}\n"
            f"Architecture: {platform.machine()}\n"
            f"System: {platform.system()}\n"
            f"Processor: {platform.processor()}\n"
            f"Current dir: {os.getcwd()}"
        )
        self.response_label.text = debug_info

if __name__ == '__main__':
    try:
        HydraApp().run()
    except Exception as e:
        # Write error to a file for debugging
        with open('/sdcard/hydra_error.log', 'w') as f:
            f.write(str(e))
EOF

# Create buildozer.spec file
echo "Creating buildozer.spec file..."
cat > buildozer.spec << 'EOF'
[app]
title = Hydra AI
package.name = hydraai
package.domain = com.hydraai
source.dir = .
source.include_exts = py,png,jpg,kv,atlas
version = 1.0
requirements = python3,kivy
orientation = portrait
osx.python_version = 3
osx.kivy_version = 1.9.1
fullscreen = 0
android.permissions = INTERNET,WRITE_EXTERNAL_STORAGE,READ_EXTERNAL_STORAGE
android.arch = armeabi-v7a
android.api = 28
android.minapi = 21
android.ndk = 19b
android.sdk = 28
android.accept_sdk_license = True
android.logcat_filters = *:S python:D
p4a.bootstrap = sdl2
p4a.branch = master
p4a.local_recipes =

[buildozer]
log_level = 2
warn_on_root = 1
EOF

# Build the APK
echo "Building APK with buildozer..."
buildozer -v android debug

# Check if the APK was built
if ls bin/*.apk 1> /dev/null 2>&1; then
    echo "=== APK built successfully! ==="
    mkdir -p ../bin
    cp bin/*.apk ../bin/hydra_ai_buildozer_armv7.apk
    echo "APK copied to ../bin/hydra_ai_buildozer_armv7.apk"
else
    echo "=== APK build failed ==="
    echo "Check the logs for errors."
fi

cd ..