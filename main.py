import kivy
from kivy.app import App
from kivy.uix.button import Button
from kivy.uix.popup import Popup
from kivy.uix.gridlayout import GridLayout
from kivy.properties import NumericProperty, ObjectProperty, StringProperty
from kivy.uix.screenmanager import Screen, ScreenManager
from kivy.config import Config

from models.homescreen import HomeScreen
from models.quater import GasLaw, Quater, UVvis, Concentration
from models.variables import *

    
Config.set('graphics', 'width', '327')
Config.set('graphics', 'height', '720')
    
    
class MainApp(App):
    def build(self):
        quaters: list[Quater] = [GasLaw, UVvis, Concentration]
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
        self.screen_manager = screen_manager
        self.quater = quater
        super().__init__(**kwargs)

    def on_kv_post(self, base_widget):
        self.ids.box_layout.add_widget(self.quater())
        self.text = self.quater.name

    def to_home(self):
        self.screen_manager.current = 'home'
                

if __name__ == '__main__':
    MainApp().run()