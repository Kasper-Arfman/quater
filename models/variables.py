if __name__ == '__main__':
    import sys
    sys.path.append(r'C:\Users\arfma005\GitHub\quater')
    
from kivy.config import Config
Config.set('graphics', 'width', '300')
Config.set('graphics', 'height', '600')

from kivy.uix.button import Button
from kivy.uix.popup import Popup
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.textinput import TextInput  # WEIRD BUG IT SETS GRAPHICS
from kivy.properties import BooleanProperty, StringProperty, NumericProperty, ListProperty, ObjectProperty
from kivy.lang import Builder

from units import *

Builder.load_file(r"models\variables.kv")

class PopupButton(Button):
    unit: Unit = ObjectProperty(MILIBAR)

class VariableEntry(BoxLayout):
    name = 'Pressure Unit'
    UNITS: list[Unit] = [
        BAR,
        MILIBAR,
        KILOBAR,
    ]
    
    value = NumericProperty(0)
    unit: Unit = ObjectProperty(None)
    
    def on_kv_post(self, *a):
        self.unit = self.UNITS[0]
            
    def collides(self, pos) -> bool:
        """Determine where the user may click to select a variable"""
        button = self.ids.toggle_button
        widget_touch_pos = button.to_widget(*pos)
        return button.collide_point(*widget_touch_pos)
    
    def on_popup_button(self, button: PopupButton=None):
        self.unit = button.unit
        self.update_value()
        self.popup.dismiss()
        return
    
    def update_value(self):
        converted_value = self.unit.from_SI(self.value)
        self.set_text(converted_value)
        
    
    def on_unit_button(self):
        self.popup = SelectUnitPopup()
        layout = self.popup.ids.layout
        for unit in self.UNITS:
            bt = PopupButton(unit=unit)
            bt.bind(on_press=self.on_popup_button)
            layout.add_widget(bt)
        self.popup.open()
        return
    
    def upon_user_input(self, text):
        """convert the input to SI and store in self.value
        TODO: Also implement deletions
        """
        val = float(text or 0)
        unit = self.unit
        self.value = unit.to_SI(val)
        # print(f"Reading {val = }\n{unit = }\n{self.value = }")
        return
    
    def set_text(self, value):
        """Writes the value to a variable"""
        self.ids.var_qty.set_value(f'{value:,.2f}')
        return    
      
class SelectUnitPopup(Popup):
    pass 

      
class VarEntryInput(BoxLayout):
    radius = NumericProperty(12)
    background_color = ListProperty([.3, .3, .3, 1])
    foreground_color = ListProperty([1, 1, 1, 1])
    cursor_color = ListProperty([1, 1, 1, 1])
    border_color = ListProperty([1, 1, 1, 1])
    border_width = NumericProperty(1)
    disabled = BooleanProperty(False)
    value = NumericProperty(0)

    upon_text = ObjectProperty(None)
    upon_user_input = ObjectProperty(None)
    
    
    def _on_text(self, *args):
        if self.upon_text:
            self.upon_text()
            
    def get_value(self):
        s: str = self.ids.text_input.text 
        s = s.replace(',', '')
        return float(s or 0)
    
    def set_value(self, val):
        self.ids.text_input.text = val
        return

      
      
class CustomTextInput(TextInput):
    upon_user_input = ObjectProperty(None)  # Property to handle user input

    def insert_text(self, substring, from_undo=False):
        super().insert_text(substring, from_undo)
        if not from_undo and self.upon_user_input:
            self.upon_user_input(self.text)
            
    # Does not exist but should be implemented
    # def delete_text(self, index, length, from_undo=False):
    #     super().delete_text(index, length, from_undo)
    #     if not from_undo and self.upon_user_input:
    #         self.upon_user_input(self.text)
    
      
        
class PressureEntry(VariableEntry):
    name = 'Pressure'
    UNITS: list[Unit] = [
        BAR,
        MILIBAR,
        KILOBAR,
    ]
    
class VolumeEntry(VariableEntry):
    name = 'Volume'
    UNITS: list[Unit] = [
        CUBIC_METER,
        LITRE,
        MILILITRE,
        MICROLITRE,
    ]
    
class AmountEntry(VariableEntry):
    name = 'Amount'
    UNITS: list[Unit] = [
        MOLE,
        # MILIMOLE,
        # MICROMOLE,
        # MOLECULE,
    ]
        
class TemperatureEntry(VariableEntry):
    name = 'Temperature'
    UNITS = [
        KELVIN,
        CELSIUS,
        FAHRENHEIT,
    ]

class AbsorbanceEntry(VariableEntry):
    name = 'Absorbance'
    UNITS = [
        ABSORBANCE_UNIT,
        # MILIAU,
    ]
    
class ConcentrationEntry(VariableEntry):
    name = 'Concentration'
    UNITS = [
        MOLAR,
        # MILIMOLAR,
        # MICROMOLAR,
        # PICOMOLAR,
    ]
    
class ExtinctionCoefficientEntry(VariableEntry):
    name = 'Extinction Coefficient'
    UNITS: list[Unit] = [
        ABSORPTIVITY_PER_CENTIMETER,
        # ABSORPTIVITY_PER_METER,
    ]
    
class DistanceEntry(VariableEntry):
    name = 'Distance'
    UNITS = [
        METER,
        # MILIMETER,
        # KILOMETER,
        # MICROMETER,
        # NANOMETER,
    ]
    
class MassEntry(VariableEntry):
    name = 'Mass'
    UNITS = [
        KILOGRAM,
        # GRAM,
        # MILIGRAM,
        # TON,
        # POUND,
    ]
    
class MolarMassEntry(VariableEntry):
    
    name = 'MolarMass'
    UNITS = [
        # KILOGRAM_PER_MOLE,
        # GRAM_PER_MOLE,
        DALTON,
        # KILODALTON,
        # BASEPAIRS,
        # KILOBASEPAIRS,
    ]
    
if __name__ == "__main__":
    from kivy.app import App
    # from quater import GasLaw, Concentration
    from kivy.config import Config
    Config.set('graphics', 'width', '327')
    Config.set('graphics', 'height', '720') 

    
    class MyApp(App):
        def build(self):
            
            # return Button()
            
            # return VolumeEntry()
            
            layout = BoxLayout(orientation='vertical')
            layout.add_widget(VolumeEntry())
            layout.add_widget(VolumeEntry(active=True, value=8))
            return layout
        
    app = MyApp()
    app.run()
    
    
    # from kivy.config import Config
    # from kivy.app import App
    # from kivy.uix.label import Label

    # # Set the window size
    # Config.set('graphics', 'width', '300')
    # Config.set('graphics', 'height', '600')

    # class MyApp(App):
    #     def build(self):
    #         return Label(text="Hello, World!")

    # if __name__ == '__main__':
    #     MyApp().run()
