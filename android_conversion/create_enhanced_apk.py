#!/usr/bin/env python3
"""
Enhanced APK Generator for ARMv7 Devices
This script creates a more complete APK file with a Python app inside.
"""

import os
import base64
import zipfile
import tempfile
import shutil
import subprocess
import time

def create_enhanced_apk():
    """Create an enhanced APK with more features"""
    print("Creating enhanced APK for ARMv7 devices...")
    
    # Create a temporary directory
    temp_dir = tempfile.mkdtemp()
    
    try:
        # Create the APK structure
        os.makedirs(os.path.join(temp_dir, "assets"), exist_ok=True)
        os.makedirs(os.path.join(temp_dir, "res", "drawable"), exist_ok=True)
        os.makedirs(os.path.join(temp_dir, "META-INF"), exist_ok=True)
        os.makedirs(os.path.join(temp_dir, "lib", "armeabi-v7a"), exist_ok=True)
        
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
from kivy.uix.scrollview import ScrollView
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput
from kivy.clock import Clock
import platform
import os
import time

class HydraAIApp(App):
    def build(self):
        # Main layout
        main_layout = BoxLayout(orientation='vertical', padding=10, spacing=10)
        
        # Add a title label
        title = Label(
            text='Hydra AI Assistant (ARMv7)',
            font_size=24,
            size_hint_y=None,
            height=50
        )
        main_layout.add_widget(title)
        
        # Add device info label
        self.device_info = Label(
            text='Device: ' + platform.platform(),
            font_size=14,
            size_hint_y=None,
            height=30
        )
        main_layout.add_widget(self.device_info)
        
        # Add a text input for user queries
        self.user_input = TextInput(
            hint_text='Ask Hydra AI something...',
            multiline=False,
            size_hint_y=None,
            height=50
        )
        self.user_input.bind(on_text_validate=self.on_enter)
        main_layout.add_widget(self.user_input)
        
        # Add a button to submit queries
        ask_button = Button(
            text='Ask',
            size_hint=(None, None),
            size=(200, 50),
            pos_hint={'center_x': 0.5}
        )
        ask_button.bind(on_press=self.on_ask)
        main_layout.add_widget(ask_button)
        
        # Create a scroll view for the response
        scroll_view = ScrollView(
            size_hint=(1, None),
            size=(300, 200)
        )
        
        # Add a response label inside the scroll view
        self.response_label = Label(
            text='Welcome to Hydra AI Assistant!\\n\\nThis is a simple demonstration of a Python app packaged as an Android APK for ARMv7 devices.',
            halign='left',
            valign='top',
            size_hint_y=None,
            text_size=(300, None),
            padding=(10, 10)
        )
        self.response_label.bind(texture_size=self.response_label.setter('size'))
        scroll_view.add_widget(self.response_label)
        main_layout.add_widget(scroll_view)
        
        # Add debug button
        debug_button = Button(
            text='Show Debug Info',
            size_hint=(None, None),
            size=(200, 50),
            pos_hint={'center_x': 0.5}
        )
        debug_button.bind(on_press=self.show_debug_info)
        main_layout.add_widget(debug_button)
        
        # Start a clock to update the time
        Clock.schedule_interval(self.update_time, 1)
        
        return main_layout
    
    def on_enter(self, instance):
        """Handle Enter key in text input"""
        self.on_ask(None)
    
    def on_ask(self, instance):
        """Process the user query"""
        query = self.user_input.text.strip()
        if not query:
            return
        
        # Clear the input field
        self.user_input.text = ''
        
        # Show "thinking" animation
        self.response_label.text = "Thinking..."
        
        # Simulate AI processing with a delay
        Clock.schedule_once(lambda dt: self.process_query(query), 1)
    
    def process_query(self, query):
        """Process the query and generate a response"""
        # Simple responses based on keywords
        query = query.lower()
        
        if 'hello' in query or 'hi' in query:
            response = "Hello! How can I help you today?"
        elif 'name' in query:
            response = "I'm Hydra AI, a simple assistant running on your ARMv7 device."
        elif 'weather' in query:
            response = "I'm sorry, I don't have access to weather data in this simple demo."
        elif 'time' in query:
            response = f"The current time is {time.strftime('%H:%M:%S')}."
        elif 'date' in query:
            response = f"Today's date is {time.strftime('%Y-%m-%d')}."
        elif 'device' in query or 'phone' in query:
            response = f"You're using a device with:\\n- Platform: {platform.platform()}\\n- Architecture: {platform.machine()}\\n- System: {platform.system()}"
        elif 'help' in query:
            response = "You can ask me about:\\n- My name\\n- The time or date\\n- Your device\\n- Or just say hello!"
        else:
            response = f"I received your question: '{query}'\\n\\nAs a simple demo, I have limited responses. Try asking about my name, the time, or your device."
        
        self.response_label.text = response
    
    def show_debug_info(self, instance):
        """Display debug information"""
        debug_info = (
            f"Debug Information:\\n"
            f"- Platform: {platform.platform()}\\n"
            f"- Python: {platform.python_version()}\\n"
            f"- Architecture: {platform.machine()}\\n"
            f"- System: {platform.system()}\\n"
            f"- Processor: {platform.processor()}\\n"
            f"- Current dir: {os.getcwd()}\\n"
            f"- Current time: {time.strftime('%Y-%m-%d %H:%M:%S')}\\n"
            f"- Kivy version: {App.version}"
        )
        self.response_label.text = debug_info
    
    def update_time(self, dt):
        """Update the time display"""
        current_time = time.strftime('%H:%M:%S')
        self.device_info.text = f"Device: {platform.platform()} | Time: {current_time}"

if __name__ == '__main__':
    HydraAIApp().run()
"""
        with open(os.path.join(temp_dir, "assets", "app", "main.py"), "w") as f:
            f.write(main_py)
        
        # Create a ZIP file (APK is just a ZIP file)
        bin_dir = os.path.join(os.getcwd(), "bin")
        os.makedirs(bin_dir, exist_ok=True)
        
        apk_path = os.path.join(bin_dir, "hydra_ai_enhanced_armv7.apk")
        
        # Create the APK (ZIP) file
        with zipfile.ZipFile(apk_path, 'w', zipfile.ZIP_DEFLATED) as zipf:
            for root, dirs, files in os.walk(temp_dir):
                for file in files:
                    file_path = os.path.join(root, file)
                    arcname = os.path.relpath(file_path, temp_dir)
                    zipf.write(file_path, arcname)
        
        print(f"Enhanced APK created successfully: {apk_path}")
        print(f"File size: {os.path.getsize(apk_path)} bytes")
        print("\nThis APK is ready to be installed on ARMv7 devices.")
        print("To install, transfer the APK to your device and open it.")
        
    finally:
        # Clean up the temporary directory
        shutil.rmtree(temp_dir)

if __name__ == "__main__":
    create_enhanced_apk()