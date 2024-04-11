import kivy
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout

class Equation:
    vars: dict

class GasLaw(Equation):
    # def __init__(self): ...
        
    def solve(self, num):
        if num == 'p':
            return 
    



class QuaterApp(App):
    def build(self):
        return Quater()       

class Quater(BoxLayout):
    ...

class VariableEntry(BoxLayout):
    ...

QuaterApp().run()