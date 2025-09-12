from kivy.app import App
from kivy.uix.button import Button
from kivy.properties import NumericProperty, ObjectProperty, StringProperty
from kivy.uix.screenmanager import Screen, ScreenManager
from kivy.config import Config

if __name__ == '__main__':
    scalef = 0.35
    w = str(int(scalef * 1080))
    h = str(int(scalef * 2400))
    Config.set('graphics', 'width', w)
    Config.set('graphics', 'height', h)
    
    
from models.homescreen import HomeScreen
from models.quater import GasLaw, Quater, UVvis, Concentration, WeightConcentration, Dilution, Diffusion
from models.variables import *
    
class MainApp(App):
    def build(self):
        quaters: list[Quater] = [UVvis, WeightConcentration, Concentration, Dilution, Diffusion]
        return CustomScreenManager(quaters)

    
class CustomScreenManager(ScreenManager):
    
    def __init__(self, quaters: list[Quater], *a, **kw):
        self.quaters = quaters
        super().__init__(*a, **kw)
        
    def on_kv_post(self, base_widget):
        self.add_widget(HomeScreen(self, self.quaters, name='home'))
        for quater in self.quaters:
            self.add_widget(QuaterScreen(self, quater, name=quater.name))
        self.current = 'home'
        
        
class QuaterScreen(Screen):
    text = StringProperty('Quater')

    def __init__(self, screen_manager: ScreenManager, quater: Quater, **kwargs):
        self.sm = screen_manager
        self.quater = quater
        super().__init__(**kwargs)

    def on_kv_post(self, base_widget):
        self.ids.box_layout.add_widget(self.quater())
        self.text = self.quater.name
        
        
class TitleButton(Button): ...
                

if __name__ == '__main__':
    MainApp().run()