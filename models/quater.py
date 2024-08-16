if __name__ == '__main__':
    import sys
    sys.path.append(r'C:\Users\arfma005\GitHub\quater')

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

Builder.load_file('models\quater.kv')

class Quater(BoxLayout):
    name: str
    ENTRIES = []
    vars = DictProperty({'R': 8.314})
    selected = ObjectProperty(None)
    
    variables: list[VariableEntry]

    def on_kv_post(self, base_widget):
        self.variables = [obj() for obj in self.ENTRIES]
        for variable_entry in self.variables:
            # self.vars[variable_entry.var] = variable_entry.default
            self.ids.entry_field.add_widget(variable_entry)
            
        self.select(variable_entry)
        
    def select(self, variable: VariableEntry):
        for var in self.variables:
            var.active = False
        variable.active = True
        self.selected = variable
    
    
    def on_touch_down(self, touch):
        for variable in self.variables:
            if variable.collides(touch.pos):
                self.select(variable)
                break
        return super().on_touch_down(touch)
    
    
    def register(self):
        return [v.value for v in self.variables]
    
    def solve(self):
        raise NotImplementedError('Please implement a solve method for this function')
    
    def solvers(self) -> list:
        raise NotImplementedError('Please implement a solve_dict method for this function')
    
    def _solve(self):
        values = self.register()
        
        i = self.variables.index(self.selected)
        functions = self.solvers()
        result = functions[i](*values)
        
        # self.selected.set_text(result)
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

    # def solve(self, selected: VariableEntry, R=8.314):
    #     vars = self.vars
    #     return {
    #            PressureEntry.var: lambda p, V, n, T:  n*R*T / V,
    #              VolumeEntry.var: lambda p, V, n, T:  n*R*T / p,
    #              AmountEntry.var: lambda p, V, n, T:  p*V / (R*T),
    #         TemperatureEntry.var: lambda p, V, n, T:  p*V / (n*R),
    #     }.get(selected.var)(vars.p, vars.V, vars.n, vars.T)
        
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

    # def solve(self, selected: VariableEntry):
    #     A = self.vars[AbsorbanceEntry.var]
    #     c = self.vars[ConcentrationEntry.var]
    #     e = self.vars[ExtinctionCoefficientEntry.var]
    #     l = self.vars[LengthEntry.var]

    #     if isinstance(selected, AbsorbanceEntry):
    #         return c * e * l
    #     elif isinstance(selected, ConcentrationEntry):
    #         return A / (e * l)
    #     elif isinstance(selected, ExtinctionCoefficientEntry):
    #         return A / (c * l)
    #     elif isinstance(selected, LengthEntry):
    #         return A / (c * e)

    #     raise ValueError('Cannot compute', selected)
    
    def solvers(self):
        return [
            lambda _, c, e, l:  c * e * l,
            lambda A, _, e, l:  A / (e * l),
            lambda A, c, _, l:  A / (c * l),
            lambda A, c, e, _:  A / (c * e),
        ]



class SolveButton(Button): ...


class Concentration(Quater):
    name = 'Concentration'
    ENTRIES = [
        MassEntry,
        MolarMassEntry,
        ConcentrationEntry,
        VolumeEntry,
    ]
    
    
    # def solve(self, selected: VariableEntry):
    #     m, M, c, V = [var.get() for var in self.variables]
        
    #     try:
    #         if isinstance(selected, MassEntry):
    #             result = M * c * V
    #         elif isinstance(selected, MolarMassEntry):
    #             result = m / (c * V)
    #         elif isinstance(selected, ConcentrationEntry):
    #             result = m / (M * V)
    #         elif isinstance(selected, VolumeEntry):
    #             result = m / (M * c)
    #         else:
    #             raise ValueError('Cannot compute', selected)
    #     except ZeroDivisionError:
    #         selected.set(-101)
    #         return
        
        
    #     print(f'{result = }')
        
        
    #     # write the output to textinput field
    #     # selected.ids.var_qty.text = '999'
    #     selected.set(result)
        
        
        
    #     return result
    
    def solvers(self):
        return [
            lambda _, M, c, V:  M * c * V,
            lambda m, _, c, V:  m / (c * V),
            lambda m, M, _, V:  m / (M * V),
            lambda m, M, c, _:  m / (M * c),        
        ]
        
    
    
    
    
if __name__ == "__main__":
    from kivy.app import App
    # from quater import GasLaw, Concentration
    from kivy.config import Config
    Config.set('graphics', 'width', '327')
    Config.set('graphics', 'height', '720') 
    
    def do_nothing(*a):
        return None
    
    # quaters = [GasLaw, Concentration]
    
    class MyApp(App):
        def build(self):
            widget = Concentration()
            return widget
        
    app = MyApp()
    app.run()