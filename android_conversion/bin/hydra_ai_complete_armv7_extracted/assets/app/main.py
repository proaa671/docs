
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
