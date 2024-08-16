if __name__ == '__main__':
    import sys
    sys.path.append(r'C:\Users\arfma005\GitHub\quater')
from os import path
from kivy.properties import NumericProperty, ObjectProperty, DictProperty
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.lang import Builder
from models.variables import (
    AbsorbanceEntry, 
    AmountEntry, 
    BoxLayout, 
    ConcentrationEntry, 
    ExtinctionCoefficientEntry, 
    DistanceEntry, 
    MassEntry, 
    MolarMassEntry, 
    PressureEntry, 
    TemperatureEntry, 
    VariableEntry, 
    VolumeEntry
)

"""TODO:
 - Pass various units as a paramter, because we might not want to display all of them
 - We also might want a custom name such as "length" for a DistanceUnit
"""

# Builder.load_file('models\quater.kv')
Builder.load_file(path.join(path.dirname(__file__), 'quater.kv'))

class Quater(BoxLayout):
    name: str
    ENTRIES = []
    vars = DictProperty({'R': 8.314})
    selected = ObjectProperty(None)
    
    variables: list[VariableEntry]

    def on_kv_post(self, base_widget):
        self.variables = [obj() for obj in self.ENTRIES]
        for variable_entry in self.variables:
            self.ids.entry_field.add_widget(variable_entry)
            
        self.select(variable_entry)
        
    def select(self, variable: VariableEntry):
        if self.selected:
            self.selected.active = False
        self.selected = variable
        self.selected.active = True
    
    
    def on_touch_down(self, touch):
        """Select variable on user touch"""
        for variable in self.variables:
            if variable.collides(touch.pos):
                self.select(variable)
                break            
        return super().on_touch_down(touch)
    
    def solvers(self) -> list:
        raise NotImplementedError('Please implement a solve_dict method for this function')
    
    def _solve(self):
        values = [v.value for v in self.variables]
        
        i = self.variables.index(self.selected)
        functions = self.solvers()
        
        try:
            result = functions[i](*values)
        except ZeroDivisionError:
            print('Attempted zero division')
            return
        
        self.selected.value = result
        self.selected.update_value()
        return


class GasLaw(Quater):
    name='Gas Law'
    ENTRIES = [
        PressureEntry,
        VolumeEntry,
        AmountEntry,
        TemperatureEntry,
    ]
        
    def solvers(self):
        R = 8.314
        return [
            lambda _, V, n, T:  n*R*T / V,
            lambda p, _, n, T:  n*R*T / p,
            lambda p, V, _, T:  p*V / (R*T),
            lambda p, V, n, _:  p*V / (n*R),
        ]


class UVvis(Quater):
    name = 'UV/vis'
    ENTRIES = [
        AbsorbanceEntry,
        ConcentrationEntry,
        ExtinctionCoefficientEntry,
        DistanceEntry,
    ]
    
    def solvers(self):
        return [
            lambda _, c, e, l:  c * e * l,
            lambda A, _, e, l:  A / (e * l),
            lambda A, c, _, l:  A / (c * l),
            lambda A, c, e, _:  A / (c * e),
        ]


class Concentration(Quater):
    name = 'Concentration'
    ENTRIES = [
        MassEntry,
        MolarMassEntry,
        ConcentrationEntry,
        VolumeEntry,
    ]
    
    def solvers(self):
        return [
            lambda _, M, c, V:  M * c * V,
            lambda m, _, c, V:  m / (c * V),
            lambda m, M, _, V:  m / (M * V),
            lambda m, M, c, _:  m / (M * c),        
        ]
        
              
class SolveButton(Button): ...
    
    
    
    
if __name__ == "__main__":
    from kivy.app import App
    from kivy.config import Config
    Config.set('graphics', 'width', '327')
    Config.set('graphics', 'height', '720') 
    
    class MyApp(App):
        def build(self):
            widget = Concentration()
            return widget
        
    app = MyApp()
    app.run()