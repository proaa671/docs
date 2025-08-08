from kivy.app import App
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.boxlayout import BoxLayout
from kivy.logger import Logger
import os
import platform

class SimpleApp(App):
    def build(self):
        # Log debug information
        Logger.info('App: Running on platform: ' + platform.platform())
        Logger.info('App: Python version: ' + platform.python_version())
        Logger.info('App: Current directory: ' + os.getcwd())
        
        # Create main layout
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
        Logger.info('App: Button pressed')
        self.response_label.text = 'Button pressed! This is a simple Android app built with Python and Kivy, optimized for ARMv7 devices.'
    
    def show_debug_info(self, instance):
        Logger.info('App: Showing debug info')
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
    # Set up logging
    import kivy.logger
    kivy.logger.Logger.setLevel(kivy.logger.LOG_LEVELS['debug'])
    
    # Run the app
    SimpleApp().run()