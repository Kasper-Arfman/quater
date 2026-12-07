if __name__ == '__main__':
    from kivy.config import Config
    import sys
    sys.path.append(r'C:\Users\arfma005\GitHub\quater')
    Config.set('graphics', 'width', '327')
    Config.set('graphics', 'height', '720') 
    
from os import path
from kivy.properties import NumericProperty, ObjectProperty, DictProperty
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.lang import Builder
from models.variables import factory, VariableEntry
from units import *

Builder.load_file(path.join(path.dirname(__file__), 'quater.kv'))


class Quater(BoxLayout):
    name: str
    variables: list[VariableEntry] = [
        factory('Var', [MILIAU], default=0.99),
        factory('Var', [ABSORBANCE_UNIT], default=0.79)
    ]
    default_selected = 1  # index which variable to select
    
    selected: VariableEntry = ObjectProperty(None)
    def on_kv_post(self, base_widget):
        self.variables = [obj() for obj in self.variables]
        for variable_entry in self.variables:
            self.ids.entry_field.add_widget(variable_entry)
        self.select(self.variables[self.default_selected])
        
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
    variables = [
        factory('Pressure', [MILIBAR, PASCAL], default=1.00),
        factory('Volume', [LITRE, CUBIC_METER]),
        factory('Amount', [MOLE, MOLECULE]),
        factory('Temperature', [KELVIN, CELSIUS], default=298)
    ]
    default_selected = 0
        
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
    variables = [
        factory('Absorbance', [ABSORBANCE_UNIT, MILIAU], default=0.10),
        factory("Concentration", [MICROMOLAR, NANOMOLAR, MILIMOLAR], default=1.00),
        factory("Extinction Coefficient", [ABSORPTIVITY_PER_CENTIMETER], default=100_000),
        factory("Path Length", [CENTIMETER, METER], default=1.00)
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
    variables = [
        factory('Mass', [GRAM, MILIGRAM, MICROGRAM, NANOGRAM], default=37.28),
        factory('Molar Mass', [G_PER_MOL, DALTON, KILODALTON, BP, KB], default=74.55),
        factory('Concentration', [MOLAR, MILIMOLAR, MICROMOLAR, NANOMOLAR], default=1),
        factory('Volume', [MILILITRE, MICROLITRE, LITRE, CUBIC_METER], default=500),
    ]
    default_selected = 0
    
    def solvers(self):
        return [
            lambda _, M, c, V:  M * c * V,
            lambda m, _, c, V:  m / (c * V),
            lambda m, M, _, V:  m / (M * V),
            lambda m, M, c, _:  m / (M * c),        
        ]
        
        
class WeightConcentration(Quater):
    name = 'Weight Concentration'
    variables = [
        factory('Weight Concentration', [G_PER_LITRE, NG_PER_MICROLITRE, WEIGHT_PERCENT], default=1),
        factory('Molar Mass', [G_PER_MOL, DALTON, KILODALTON, BP, KB], default=1),
        factory('Concentration', [MOLAR, MILIMOLAR, MICROMOLAR, NANOMOLAR], default=1),
    ]
    default_selected = 2
    
    def solvers(self):
        return [
            lambda _, M, c:  M * c,
            lambda g, _, c:  g/c,
            lambda g, M, _:  g/M,  
        ]
        


class Dilution(Quater):
    name = 'Dilution'
    variables = [
        factory('Concentration 1', [MOLAR, MILIMOLAR, MICROMOLAR, NANOMOLAR], default=1),
        factory('Volume 1', [MILILITRE, MICROLITRE, LITRE, CUBIC_METER], default=1),
        factory('Concentration 2', [MOLAR, MILIMOLAR, MICROMOLAR, NANOMOLAR], default=1),
        factory('Volume 2', [MILILITRE, MICROLITRE, LITRE, CUBIC_METER], default=1),
    ]
    default_selected = 0

    def solvers(self):
        return [
            lambda c1, V1, c2, V2:  c2 * V2 / V1,
            lambda c1, V1, c2, V2:  c2 * V2 / c1,
            lambda c1, V1, c2, V2:  c1 * V1 / V2,
            lambda c1, V1, c2, V2:  c1 * V1 / c2,
        ]


class Diffusion(Quater):
    name = 'Diffusion'
    variables = [
        factory('Distance', [MICROMETER, NANOMETER, METER, CENTIMETER], default=1),
        factory('Radius', [NANOMETER, MICROMETER], default=75),
        factory('Time', [MILISECOND, SECOND, MINUTE, HOUR], default=171.80),
        factory('Viscosity', [CENTIPOISE, PASCAL_SECOND], default=1),
        factory('Temperature', [KELVIN], default=298.15),
    ]
    default_selected = 0

    def solvers(self):
        d = 1  # dimensional
        k = 1.38e-23
        pi = 3.141592653589793

        x = lambda x, r, t, n, T: 6*pi*n*r * x**2 == 2*d*t * k*T

        return [
            lambda x, r, t, n, T: (2*d*t*k*T / (6*pi*n*r    ))**0.5,
            lambda x, r, t, n, T:  2*d*t*k*T / (6*pi*n * x**2),
            lambda x, r, t, n, T:  6*pi*n*r*x**2 / (2*d * k*T),
            lambda x, r, t, n, T:  2*d*t*k*T / (6*pi * r*x**2),
            lambda x, r, t, n, T:  6*pi*n*r*x**2 / (2*d*t*k),
        ]


class SolveButton(Button): ...
    
    
    
    
if __name__ == "__main__":
    from kivy.app import App
    

    
    class MyApp(App):
        def build(self):
            widget = UVvis()
            return widget
        
    app = MyApp()
    app.run()