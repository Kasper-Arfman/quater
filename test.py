from kivy.app import App
from kivy.lang import Builder
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button

kv_string = """
<ColorChangingBoxLayout>:
    color: 1, 0, 0, 1
    canvas.before:
        Color:
            rgba: self.color
        Rectangle:
            pos: self.pos
            size: self.size

<ColorChangingButton>:
    text: 'Press me to change color'
    on_press: root.parent.change_color()

BoxLayout:
    orientation: 'vertical'
    ColorChangingBoxLayout:
        id: layout
        ColorChangingButton:
            size_hint_y: None
            height: '48dp'
"""

class ColorChangingBoxLayout(BoxLayout):
    # color = [1, 0, 0, 1]  # Red color initially

    def change_color(self):
        if self.color == [1, 0, 0, 1]:  # If current color is red
            self.color = [0, 1, 0, 1]    # Change to green
        else:
            self.color = [1, 0, 0, 1]    # Change to red

class ColorChangingButton(Button):
    pass

class TestApp(App):
    def build(self):
        return Builder.load_string(kv_string)

if __name__ == '__main__':
    TestApp().run()