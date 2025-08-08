#!/usr/bin/env python3
"""
Kivy Launcher App Generator
This script creates a Python app that can be run with Kivy Launcher on Android.
"""

import os
import shutil
import zipfile

def create_kivy_launcher_app():
    """Create a Python app that can be run with Kivy Launcher on Android"""
    print("Creating Kivy Launcher app for ARMv7 devices...")
    
    # Create the app directory structure
    app_dir = os.path.join(os.getcwd(), "kivy_launcher_app")
    os.makedirs(app_dir, exist_ok=True)
    
    # Create main.py
    main_py = """
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput
import platform
import os

class HydraApp(App):
    def build(self):
        # Main layout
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
        
        # Add a text input
        self.text_input = TextInput(
            hint_text='Type something here...',
            multiline=False,
            size_hint_y=None,
            height=40
        )
        layout.add_widget(self.text_input)
        
        # Add a button
        button = Button(
            text='Submit',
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
        text = self.text_input.text
        if text:
            self.response_label.text = f'You typed: {text}'
        else:
            self.response_label.text = 'Please type something in the text field.'
    
    def show_debug_info(self, instance):
        debug_info = (
            f"Platform: {platform.platform()}\\n"
            f"Python: {platform.python_version()}\\n"
            f"Architecture: {platform.machine()}\\n"
            f"System: {platform.system()}\\n"
            f"Processor: {platform.processor()}\\n"
            f"Current dir: {os.getcwd()}"
        )
        self.response_label.text = debug_info

if __name__ == '__main__':
    try:
        HydraApp().run()
    except Exception as e:
        # Write error to a file for debugging
        with open('hydra_error.log', 'w') as f:
            f.write(str(e))
"""
    with open(os.path.join(app_dir, "main.py"), "w") as f:
        f.write(main_py)
    
    # Create android.txt (required for Kivy Launcher)
    android_txt = """title=Hydra AI Assistant
author=OpenHands
orientation=portrait
"""
    with open(os.path.join(app_dir, "android.txt"), "w") as f:
        f.write(android_txt)
    
    # Create icon.png (64x64 pixel icon)
    # For simplicity, we'll copy an existing icon if available
    icon_path = os.path.join(os.getcwd(), "bin", "hydra_ai_complete_armv7_extracted", "res", "drawable", "icon.png")
    if os.path.exists(icon_path):
        shutil.copy(icon_path, os.path.join(app_dir, "icon.png"))
    
    # Create a ZIP file for easy transfer to Android
    zip_path = os.path.join(os.getcwd(), "bin", "hydra_ai_kivy_launcher.zip")
    with zipfile.ZipFile(zip_path, 'w', zipfile.ZIP_DEFLATED) as zipf:
        for root, dirs, files in os.walk(app_dir):
            for file in files:
                file_path = os.path.join(root, file)
                arcname = os.path.relpath(file_path, app_dir)
                zipf.write(file_path, arcname)
    
    print(f"Kivy Launcher app created successfully!")
    print(f"App directory: {app_dir}")
    print(f"ZIP file: {zip_path}")
    print(f"File size: {os.path.getsize(zip_path)} bytes")
    print("\nTo use this app with Kivy Launcher:")
    print("1. Install Kivy Launcher from Google Play Store")
    print("2. Extract the ZIP file to your Android device at:")
    print("   /sdcard/kivy/hydraai/")
    print("3. Open Kivy Launcher and select 'Hydra AI Assistant'")

if __name__ == "__main__":
    create_kivy_launcher_app()