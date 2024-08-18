from os import path
from kivy.config import Config

if __name__ == '__main__':
    import sys
    sys.path.append(r'C:\Users\arfma005\GitHub\quater')
    Config.set('graphics', 'width', '327')
    Config.set('graphics', 'height', '720')

from kivy.uix.button import Button
from kivy.uix.popup import Popup
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.textinput import TextInput  # WEIRD BUG IT SETS GRAPHICS
from kivy.properties import BooleanProperty, StringProperty, NumericProperty, ListProperty, ObjectProperty
from kivy.lang import Builder

from units import *

Builder.load_file(path.join(path.dirname(__file__), 'variables.kv'))

class PopupButton(Button):
    unit: Unit = ObjectProperty(MILIBAR)


class VariableEntry(BoxLayout):
    name = 'Variable Name'
    units: list[Unit] = [BAR, MILIBAR, KILOBAR]
    default = 1.23
    
    active: bool = BooleanProperty(True)
    value: float = NumericProperty(0)
    unit: Unit = ObjectProperty(None)
    
    def on_kv_post(self, *a):
        self.unit = self.units[0]
        self.value = self.unit.to_SI(self.default)
        self.update_value()
   
    def upon_user_input(self, text: str):
        value = self.read_text(text)
        self.set_value(value, self.unit)
    
    def read_text(self, text: str) -> float:
        return float('0'+text.replace(',', '')) 
         
    def set_value(self, value: float, unit: Unit=None):
        if unit is not None: 
            value = unit.to_SI(value)
        self.value = value
        
    def on_unit_button(self):
        self.popup = SelectUnitPopup()
        layout: BoxLayout = self.popup.ids.layout
        for unit in self.units:
            bt = PopupButton(unit=unit)
            bt.bind(on_press=self.on_popup_button)
            layout.add_widget(bt)
        self.popup.open()
    
    def on_popup_button(self, button: PopupButton=None):
        self.unit = button.unit
        self.update_value()
        self.popup.dismiss()
        
    def update_value(self):
        converted_value = self.unit.from_SI(self.value)
        self.set_text(converted_value)   
            
    def collides(self, pos) -> bool:
        """Determine where the user may click to select a variable"""
        button: Button = self.ids.toggle_button
        widget_touch_pos = button.to_widget(*pos)
        return button.collide_point(*widget_touch_pos)
    
    def set_text(self, value):
        """Writes the value to a variable"""
        self.ids.var_qty.set_value(f'{value:,.2f}')
      
      
class VarEntryInput(BoxLayout):
    background_color = ListProperty([.3, .3, .3, 1])
    foreground_color = ListProperty([1, 1, 1, 1])
    cursor_color = ListProperty([1, 1, 1, 1])
    border_color = ListProperty([1, 1, 1, 1])
    border_width = NumericProperty(1)

    upon_text = ObjectProperty(None)
    upon_user_input = ObjectProperty(None)
    
    def _on_text(self, *args):
        if self.upon_text:
            self.upon_text()
            
    def get_value(self):
        s: str = self.ids.text_input.text 
        return float('0' + s.replace(',', ''))
    
    def set_value(self, val):
        self.ids.text_input.text = val
        return

      
class CustomTextInput(TextInput):
    upon_user_input = ObjectProperty(None)  # Property to handle user input

    def insert_text(self, substring, from_undo=False):
        super().insert_text(substring, from_undo)
        if not from_undo and self.upon_user_input:
            self.upon_user_input(self.text)
    
    def on_touch_down(self, touch):
        if self.collide_point(*touch.pos) and not self.disabled:
            self.text = ''
        return super().on_touch_down(touch)
    
    
class SelectUnitPopup(Popup): ...
    
    
def factory(name, units, default=1):
    return type(f'{name}', (VariableEntry,), dict(name=name, units=units, default=default))
    
if __name__ == "__main__":
    from kivy.app import App
    
    VolumeEntry = factory('PressureEntry', [MILIBAR, BAR], default=987)

    class MyApp(App):
        def build(self):
            layout = BoxLayout(orientation='vertical')
            layout.add_widget(VolumeEntry())
            layout.add_widget(VolumeEntry(active=True, value=8))
            return layout
        
    app = MyApp()
    app.run()