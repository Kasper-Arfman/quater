from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.properties import ObjectProperty

class MyBoxLayout(BoxLayout):

    def __init__(self, **kwargs):
        super(MyBoxLayout, self).__init__(**kwargs)

    def on_kv_post(self, base_widget):
        # Populate the BoxLayout with buttons
        for i in range(5):
            btn = Button(text=f"Button {i+1}")
            self.ids.box_layout.add_widget(btn)

class MyApp(App):
    def build(self):
        return MyBoxLayout()

if __name__ == '__main__':
    MyApp().run()
