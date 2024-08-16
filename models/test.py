from kivy.config import Config
from kivy.app import App
from kivy.uix.label import Label

# Set the window size
Config.set('graphics', 'width', '300')
Config.set('graphics', 'height', '600')

class MyApp(App):
    def build(self):
        return Label(text="Hello, World!")

if __name__ == '__main__':
    MyApp().run()
