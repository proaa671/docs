from kivy.app import App
from kivy.lang import Builder
from kivy.uix.boxlayout import BoxLayout

# Load the kv file
Builder.load_file('hydra.kv')

class HydraApp(App):
    def build(self):
        return BoxLayout()
    
    def on_button_press(self):
        self.root.ids.response_label.text = 'Button pressed! This is a simple Android app built with Python and Kivy.'

if __name__ == '__main__':
    HydraApp().run()