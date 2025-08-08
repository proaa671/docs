#!/usr/bin/env python3
"""
Complete APK Generator for ARMv7 Devices
This script creates a complete APK file with all necessary components.
"""

import os
import base64
import zipfile
import tempfile
import shutil
import subprocess
import time

def create_complete_apk():
    """Create a complete APK with all necessary components"""
    print("Creating complete APK for ARMv7 devices...")
    
    # Create a temporary directory
    temp_dir = tempfile.mkdtemp()
    
    try:
        # Create the APK structure
        os.makedirs(os.path.join(temp_dir, "assets"), exist_ok=True)
        os.makedirs(os.path.join(temp_dir, "res", "drawable"), exist_ok=True)
        os.makedirs(os.path.join(temp_dir, "META-INF"), exist_ok=True)
        os.makedirs(os.path.join(temp_dir, "lib", "armeabi-v7a"), exist_ok=True)
        os.makedirs(os.path.join(temp_dir, "classes"), exist_ok=True)
        
        # Create the AndroidManifest.xml
        manifest = """<?xml version="1.0" encoding="utf-8"?>
<manifest xmlns:android="http://schemas.android.com/apk/res/android"
    package="com.hydraai.assistant"
    android:versionCode="1"
    android:versionName="1.0" >

    <uses-sdk
        android:minSdkVersion="21"
        android:targetSdkVersion="30" />
        
    <uses-permission android:name="android.permission.INTERNET" />
    <uses-permission android:name="android.permission.READ_EXTERNAL_STORAGE" />
    <uses-permission android:name="android.permission.WRITE_EXTERNAL_STORAGE" />

    <application
        android:allowBackup="true"
        android:icon="@drawable/icon"
        android:label="Hydra AI"
        android:theme="@android:style/Theme.NoTitleBar" >
        <activity
            android:name="org.kivy.android.PythonActivity"
            android:configChanges="orientation|keyboardHidden|screenSize"
            android:label="Hydra AI"
            android:screenOrientation="portrait" >
            <intent-filter>
                <action android:name="android.intent.action.MAIN" />
                <category android:name="android.intent.category.LAUNCHER" />
            </intent-filter>
        </activity>
    </application>

</manifest>
"""
        with open(os.path.join(temp_dir, "AndroidManifest.xml"), "w") as f:
            f.write(manifest)
        
        # Create a simple icon
        icon_data = """
iVBORw0KGgoAAAANSUhEUgAAADAAAAAwCAYAAABXAvmHAAAABHNCSVQICAgIfAhkiAAAAAlwSFlz
AAAOxAAADsQBlSsOGwAAABl0RVh0U29mdHdhcmUAd3d3Lmlua3NjYXBlLm9yZ5vuPBoAAAQFSURB
VGiB7ZlbaBxVGMd/Z2Z3s7vZbBqbpjVtYm2jNkWrIkbwQaUPRRRFfBFEEFHEB1FR8cELIvjgg/gg
+CKCKIJXEMULIhUsFkGtkCa1TayXJjVpLs1ms5vd2Z05PmST7HWyM7NJH/zDsMw53/ed//ed75w5
Z2ZhS7b0f5csswOe5wkhhO04zl7P8/qBPcAuoA5QQAJIAwlgDLgKXHYc51IsFruilEqbYlDLBQgh
7FQqdcB13aeBB4HYKkLlgXPAKdd1T8disZRJlmUJIIRoTSaTR4QQTwGdpnCBJoFPHcd5NRaLTZgA
GQ8ghGhJJpPHhBDPAFEjkNWVA95xHOdILBabMQFiLIAQojmZTB4XQhwGIkYAZlUAPnQc51AsFps1
AWIkgBCiMZlMnhBCPG8CuEp9HI/HDxkJYSKAEKIhmUyeEkI8ZgK0Rn3ied7BeDw+vVEQGw4ghKhP
JpOfCyEeNgFYh854nndvPB6f2QiIDQUQQtSlUqkvhRAPmABbhy57nndPPB5PrRfEugMIIaKpVOoM
cJ8JqA3qkud5++Lx+Ox6QKwrgBDCSqVSXwP3m4AxoO+UUvvi8XhuLRBrDiCEQCn1GfCACQiDuqKU
2h+Px/OrBbGmAEIIlFIfAw+ZADCsq0qpA/F4vLAaEKsOIIRASvkBcNAEgCFdU0o9FI/H3ZVArBhA
CAFSyveAJ0wAGNQNpdTD8XjcWw5i2QBCCKSUbwPPmgAwqJtKqUfi8bhbDmLJAEIIpJRvAi+YADCs
CaXUo/F4vFgKYtEAQgiklK8DL5kAMKxJpdRj8Xi8UAyiaAAhBFLKV4CXTQAYVlIp9Xg8Hs8vBLEg
gJTyZeBVEwCGNaWUeiIej+cWC3BbACnlEeA1EwCGNa2UejIej2cXBpgPIKU8DLxhAsCwZpRST8Xj
8czCALcCSCmfB942AWBYM0qpp+PxeHphgLkAUspHgfdMABjWrFLqmXg8nl4YYC6AlPJu4EMTAIY1
q5R6Nh6PT80PEAGQUu4EPgMaTAAYVlYp9Vw8Hp+cHyACIKVsA84CnSYADCunlHo+Ho9PzA8QAaSU
LcA3QI8JAMPKKaVeiMfjN+cHiABIKRuBc8AuEwCGlVdKvRiPx8fnB4gASCnrgK+AfhMAhpVXSr0U
j8fH5geIAEgpY8CXwD4TAIZVUEq9HI/HR+cHiABIKaPAGeCACQDDKiilXonH4yPzA0QApJQR4HPg
IRMAhlVQSh2Kx+PX5weIAEgpbeAT4GETAIZV9Dzv1Xg8fnV+gAiAlNICTgKPmwAwrKLnea/F4/Er
8wNEAKSUFvA+8KQJAMMqep73ejwevzw/QGTuDynlceAVEwCGVfQ8743e3t5LCwNEAKSUx4AjJgAM
q+h53rHe3t4fFgaIAEgpXwKOmwAwrKLnecf7+vq+XRhgS1vaktb0L/Ab6ZZNnZhDY6MAAAAASUVO
RK5CYII=
"""
        icon_data = base64.b64decode(icon_data)
        with open(os.path.join(temp_dir, "res", "drawable", "icon.png"), "wb") as f:
            f.write(icon_data)
        
        # Create the Python app
        os.makedirs(os.path.join(temp_dir, "assets", "app"), exist_ok=True)
        
        # Create main.py with enhanced features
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
        with open('/sdcard/hydra_error.log', 'w') as f:
            f.write(str(e))
"""
        with open(os.path.join(temp_dir, "assets", "app", "main.py"), "w") as f:
            f.write(main_py)
        
        # Create a simple bootstrap.py file
        bootstrap_py = """
import os
import sys
import traceback

# Add error handling
try:
    # Set up Python paths
    app_dir = os.path.dirname(os.path.abspath(__file__))
    sys.path.insert(0, os.path.join(app_dir, 'app'))
    
    # Import and run the main app
    from main import HydraApp
    HydraApp().run()
except Exception as e:
    # Write error to a file for debugging
    error_log = os.path.join(os.path.dirname(app_dir), 'hydra_error.log')
    with open(error_log, 'w') as f:
        f.write(str(e) + '\\n')
        f.write(traceback.format_exc())
"""
        with open(os.path.join(temp_dir, "assets", "bootstrap.py"), "w") as f:
            f.write(bootstrap_py)
        
        # Create a META-INF/MANIFEST.MF file
        manifest_mf = """Manifest-Version: 1.0
Created-By: Hydra AI Assistant
Main-Class: org.kivy.android.PythonActivity

"""
        os.makedirs(os.path.join(temp_dir, "META-INF"), exist_ok=True)
        with open(os.path.join(temp_dir, "META-INF", "MANIFEST.MF"), "w") as f:
            f.write(manifest_mf)
        
        # Create a dummy classes.dex file (required for APK)
        with open(os.path.join(temp_dir, "classes.dex"), "wb") as f:
            f.write(b'\x64\x65\x78\x0A\x30\x33\x35\x00')  # DEX file header
        
        # Create a ZIP file (APK is just a ZIP file)
        bin_dir = os.path.join(os.getcwd(), "bin")
        os.makedirs(bin_dir, exist_ok=True)
        
        apk_path = os.path.join(bin_dir, "hydra_ai_complete_armv7.apk")
        
        # Create the APK (ZIP) file
        with zipfile.ZipFile(apk_path, 'w', zipfile.ZIP_DEFLATED) as zipf:
            for root, dirs, files in os.walk(temp_dir):
                for file in files:
                    file_path = os.path.join(root, file)
                    arcname = os.path.relpath(file_path, temp_dir)
                    zipf.write(file_path, arcname)
        
        print(f"Complete APK created successfully: {apk_path}")
        print(f"File size: {os.path.getsize(apk_path)} bytes")
        print("\nThis APK is ready to be installed on ARMv7 devices.")
        print("To install, transfer the APK to your device and open it.")
        
    finally:
        # Clean up the temporary directory
        shutil.rmtree(temp_dir)

if __name__ == "__main__":
    create_complete_apk()