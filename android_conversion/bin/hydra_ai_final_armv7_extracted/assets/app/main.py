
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
            f"Processor: {platform.processor()}"
        )
        self.response_label.text = debug_info

if __name__ == '__main__':
    HydraApp().run()
