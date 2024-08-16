from kivy.app import App
from kivy.uix.label import Label
from kivy.config import Config
from kivy.metrics import sp, pt, inch
from kivy.core.window import Window

# Set a starting DPI
Config.set('graphics', 'dpi', '200')  # Default is around 160 DPI

class HelloWorldApp(App):
    def build(self):
        # Create a simple label with a font size defined in sp (scale-independent pixels)
        label = Label(
            text='Hello, World!',
            font_size=pt(20) # Font size in sp (will scale with DPI)
        )

        # Adjust window size to better visualize DPI effect
        Window.size = (400, 300)  # Small window to see DPI effect clearly
        return label

if __name__ == '__main__':
    HelloWorldApp().run()
