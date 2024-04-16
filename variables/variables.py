from kivy.uix.button import Button
from kivy.uix.popup import Popup
from kivy.uix.boxlayout import BoxLayout

class VariableEntry(BoxLayout):
    var = 'x'
    default = 1
    SI = 'X'
    UNITS = {
        'mbar':1e-3, 
        'bar':1, 
        'psi':1, 
        'atm':1,
        }
    
    def on_button(self, button: Button):
        self.unit = button.text
        self.popup.dismiss()
        self.register()
    
    def select_unit(self):
        self.popup = Popup()
        
        layout = BoxLayout(orientation='vertical')
        for u in self.UNITS:
            bt = Button(text=u)
            bt.bind(on_press=self.on_button)
            layout.add_widget(bt)
            
        self.popup.add_widget(layout)
            
        self.popup.open()
        return
    
    def register(self):
        qty = float(self.ids.var_qty.text or 0)
        unit = self.unit
        magn = self.UNITS.get(unit)        
        self.parent.parent.parent.vars[self.var] = qty * magn
        
    def change_color(self, is_active):
        if is_active:
            self.color = self.color_selected
        else:
            self.color = self.color_default
        
class PressureEntry(VariableEntry):
    var = 'p'
    SI = 'bar'
    UNITS = {
        'mbar': 1e-3, 
        'bar': 1, 
        'psi': 1, 
        'atm': 1,
        }
    
class VolumeEntry(VariableEntry):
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
    var = 'n'
    SI = 'mol'
    UNITS = {
        'mol': 1,
        'molecules': 6.22e-23,
    }
        
class TemperatureEntry(VariableEntry):
    var = 'T'
    SI = 'K'
    UNITS = {
        'K': 1,
        'C': 2,  # this doesn't actually work yet
    }

class AbsorbanceEntry(VariableEntry):
    var = 'A'
    SI = '-'
    UNITS = {
        '-': 1,
        'C': 2,  # this doesn't actually work yet
    }
    
class ConcentrationEntry(VariableEntry):
    var = 'c'
    SI = 'M'
    UNITS = {
        'M': 1,
        'mM': 1e-3,  # this doesn't actually work yet
    }
    
class ExtinctionCoefficientEntry(VariableEntry):
    var = 'e'
    SI = 'x'
    UNITS = {
        'x': 1,
        'C': 2,  # this doesn't actually work yet
    }
    
class LengthEntry(VariableEntry):
    var = 'L'
    SI = 'm'
    UNITS = {
        'm': 1,
        'mm': 1e-3,  # this doesn't actually work yet
    }