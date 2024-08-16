if __name__ == '__main__':
    import sys
    sys.path.append(r'C:\Users\arfma005\GitHub\quater')

from kivy.uix.button import Button
from kivy.uix.popup import Popup
from kivy.uix.boxlayout import BoxLayout
from kivy.properties import BooleanProperty, StringProperty, NumericProperty, ListProperty
from kivy.lang import Builder

from units import MILIBAR

Builder.load_file(r"models\variables.kv")


class VariableEntry(BoxLayout):
    name = 'Variable'
    var = 'units'
    default = 1
    SI = 'units'
    UNITS = {
        'mbar':1e-3, 
        'units':1, 
        'psi':1, 
        'atm':1,
        'unit1': 1,
        'unit2': 1,
        'unit3': 1,
        'unit4': 1,
        'unit5': 1,
        }
    
    active = BooleanProperty(False)
    # user_input = StringProperty('')
            
    def collides(self, pos) -> bool:
        """Determine where the user may click to select a variable"""
        button = self.ids.toggle_button
        widget_touch_pos = button.to_widget(*pos)
        return button.collide_point(*widget_touch_pos)
    
    def on_popup_button(self, button: Button):
        # self.unit = button.text
        # self.popup.dismiss()
        # self.get()
        # Get the unit
        # Get the value in SI
        # Convert SI to unit
        # set the text
        pass
    
    def select_unit(self):
        self.popup = SelectUnitPopup()
        layout = self.popup.ids.layout
        for u in self.UNITS:
            bt = PopupButton(text=u)
            bt.bind(on_press=self.on_popup_button)
            layout.add_widget(bt)
        self.popup.open()
        return
  
    def register(self):
        """Read textinput and unit and store in a variable"""
        raise NotImplementedError('still need to do this')
    
    def get(self):
        """Lookup value from variable"""
        qty = float(self.ids.var_qty.value)
        unit = self.unit
        magn = self.UNITS.get(unit)  
        value = qty * magn
        return value
    
    def set(self, value):
        """Writes the value to a variable"""
        self.ids.var_qty.text = f'{value:,.2f}'
        return
      
    def change_color(self, is_active):
        if is_active:
            self.color = self.color_selected
        else:
            self.color = self.color_default
      
      
class SelectUnitPopup(Popup):
    pass 

class PopupButton(Button): ...
      
      
class VarEntryInput(BoxLayout):
    radius = NumericProperty(12)
    background_color = ListProperty([0, 0, 0, 1])
    foreground_color = ListProperty([1, 1, 1, 1])
    cursor_color = ListProperty([1, 1, 1, 1])
    border_color = ListProperty([1, 1, 1, 1])
    border_width = NumericProperty(1)
    disabled = BooleanProperty(False)
    value = NumericProperty(0)
      
      
      
        
class PressureEntry(VariableEntry):
    name = 'Pressure'
    var = 'p'
    SI = 'bar'
    UNITS = {
        'mbar': 1e-3, 
        'bar': 1, 
        'psi': 1, 
        'atm': 1,
        }
    
class VolumeEntry(VariableEntry):
    name = 'Volume'
    var = 'V'
    SI = 'm3'
    UNITS = {
        'L': 1e-3, 
        'mm3': 1e-9,
        'cm3': 1e-6,
        'dm3': 1e-3,
        'm3': 1, 
        # 'cc': 1, 
        # 'gal': 1,
        }
    
class AmountEntry(VariableEntry):
    name = 'Amount'
    var = 'n'
    SI = 'mol'
    UNITS = {
        'mol': 1,
        'molecules': 6.22e-23,
    }
        
class TemperatureEntry(VariableEntry):
    name = 'Temperature'
    var = 'T'
    SI = 'K'
    UNITS = {
        'K': 1,
        'C': 2,  # this doesn't actually work yet
    }

class AbsorbanceEntry(VariableEntry):
    name = 'Absorbance'
    var = 'A'
    SI = 'au'
    UNITS = {
        'au': 1,
        'C': 2,  # this doesn't actually work yet
    }
    
class ConcentrationEntry(VariableEntry):
    name = 'Concentration'
    var = 'c'
    SI = 'M'
    UNITS = {
        'M': 1,
        'mM': 1e-3,  # this doesn't actually work yet
    }
    
class ExtinctionCoefficientEntry(VariableEntry):
    name = 'Extinction Coefficient'
    var = 'e'
    SI = 'x'
    UNITS = {
        'x': 1,
        'C': 2,  # this doesn't actually work yet
    }
    
class LengthEntry(VariableEntry):
    name = 'Length'
    var = 'L'
    SI = 'm'
    UNITS = {
        'm': 1,
        'mm': 1e-3,  # this doesn't actually work yet
    }
    
class MassEntry(VariableEntry):
    name = 'Mass'
    var = 'm'
    SI = 'kg'
    UNITS = {
        'kg': 1,
        'g': 1e-3,
        'mg': 1e-6,
    }
    
class MolarMassEntry(VariableEntry):
    
    name = 'MolarMass'
    var = 'M'
    SI = 'g/mol'
    UNITS = {
        'g/mol': 1,
        'kDa':  1e3,
        'bp': 650,
        'kb': 650e3,
    }
    
if __name__ == "__main__":
    from kivy.app import App
    # from quater import GasLaw, Concentration
    from kivy.config import Config
    Config.set('graphics', 'width', '327')
    Config.set('graphics', 'height', '720') 

    
    class MyApp(App):
        def build(self):
            
            layout = BoxLayout(orientation='vertical')
            layout.add_widget(VariableEntry())
            layout.add_widget(VariableEntry(active=True))
            return layout
        
    app = MyApp()
    app.run()