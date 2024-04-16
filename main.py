import kivy
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.popup import Popup
from kivy.uix.gridlayout import GridLayout
from kivy.properties import StringProperty, NumericProperty, DictProperty
from kivy.uix.dropdown import DropDown
from kivy.uix.popup import Popup
from kivy.uix.label import Label

from variables import *


class Quation(BoxLayout):
    ENTRIES = []
    vars = DictProperty({
        # 'Constant1': 1.234,
    })
    
    def __init__(self, **kw):
        # Create entry fields
        self.entries: list[VariableEntry] = [e() for e in self.ENTRIES]
        for entry in self.entries:
            self.vars[entry.var] = entry.default
            
        super().__init__(**kw)
                
        # populate a scrollview
        for entry in self.entries:
            self.ids.entry_field.add_widget(entry)
        return
        
    # @zerodivision_popup        
    def solve(self, var: str): ...


class GasLaw(Quation):
    ENTRIES = [
        PressureEntry,
        VolumeEntry,
        AmountEntry,
        TemperatureEntry,
    ]
    vars = DictProperty({
        'R': 8.314,
    })
        
    # @zerodivision_popup        
    def solve(self, selected: str):
        var = selected.var
        vars = self.vars
        if var == PressureEntry.var:
            result = vars.n * vars.R * vars.T / vars.V
            vars.p = result
        if var == 'V':
            result = vars.n * vars.R * vars.T / vars.p
            vars.V = result
        if var == 'n':
            result = vars.p * vars.V / (vars.R * vars.T)
            vars.n = result
        if var == 'R':
            result = vars.p * vars.V / (vars.n * vars.T)
            vars.R = result
        if var == 'T':
            result = vars.p * vars.V / (vars.n * vars.R)
            vars.T = result
        print(result)
        
        # update the solution
        # convert solution to respective unit
        # display it in the input field
        selected.ids.var_qty.text = str(result)
        
        return
    
class UVvis(Quation):
    ENTRIES = [
        AbsorbanceEntry,
        ConcentrationEntry,
        # ExtinctionCoefficientEntry,
        LengthEntry,
    ]
    vars = DictProperty({
        'R': 8.314,
    })
        
    # @zerodivision_popup        
    def solve(self, var: str):
        vars = self.vars
        if var == 'p':
            vars.p = vars.n * vars.R * vars.T / vars.V
        if var == 'V':
            vars.V = vars.n * vars.R * vars.T / vars.p
        if var == 'n':
            vars.n = vars.p * vars.V / (vars.R * vars.T)
        if var == 'R':
            vars.R = vars.p * vars.V / (vars.n * vars.T)
        if var == 'T':
            vars.T = vars.p * vars.V / (vars.n * vars.R)
        return
 
 
class TestLayout(BoxLayout): ...
 
class QuaterApp(App):
    def build(self):
        # return UVvis()  
        return GasLaw()  
        # return TestLayout()
    
if __name__ == '__main__':
    QuaterApp().run()