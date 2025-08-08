#!/bin/bash

echo "=== Creating APK using python-for-android ==="

# Install required packages
echo "Installing required packages..."
pip install python-for-android

# Create a directory for the app
mkdir -p p4a_app
cd p4a_app

# Create a simple Python app
echo "Creating Python app..."
cat > main.py << 'EOF'
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
import platform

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
        
        return layout
    
    def on_button_press(self, instance):
        self.response_label.text = 'Button pressed! This is a simple Android app built with Python and Kivy, optimized for ARMv7 devices.'

if __name__ == '__main__':
    HydraApp().run()
EOF

# Create a p4a distribution
echo "Building APK with python-for-android..."
p4a apk --private . --package=com.hydraai.app --name="Hydra AI" --version=1.0 \
    --bootstrap=sdl2 --requirements=kivy --arch=armeabi-v7a \
    --orientation=portrait --permission=INTERNET \
    --permission=WRITE_EXTERNAL_STORAGE --permission=READ_EXTERNAL_STORAGE

# Check if the APK was built
if ls *.apk 1> /dev/null 2>&1; then
    echo "=== APK built successfully! ==="
    mkdir -p ../bin
    cp *.apk ../bin/hydra_ai_p4a_armv7.apk
    echo "APK copied to ../bin/hydra_ai_p4a_armv7.apk"
else
    echo "=== APK build failed ==="
    echo "Check the logs for errors."
fi

cd ..