if __name__ == '__main__':
    import sys
    sys.path.append(r'C:\Users\arfma005\GitHub\quater')

from kivy.uix.button import Button
from kivy.uix.screenmanager import Screen, ScreenManager
from kivy.lang import Builder
from os import path

from models.variables import Button
from models.quater import Quater
    
    
Builder.load_file(path.join(path.dirname(__file__), 'homescreen.kv'))


class HomeScreen(Screen):
    def __init__(self, screen_manager: ScreenManager, quaters: list[Quater], **kwargs):
        self.sm = screen_manager
        self.quaters = quaters
        super().__init__(**kwargs)

    def on_kv_post(self, base_widget):
        for quater in self.quaters:
            bt = HomeScreenButton(text=quater.name)
            bt.bind(on_press=self.on_button)
            self.ids.quater_list.add_widget(bt)

    def on_button(self, button: Button=None):
        self.sm.transition.direction = 'left'
        self.sm.current = button.text
        
        
        
class HomeScreenButton(Button): ...

    
    
if __name__ == '__main__':
    from kivy.app import App
    from quater import GasLaw, Concentration
    from kivy.config import Config
    Config.set('graphics', 'width', '327')
    Config.set('graphics', 'height', '720') 
    
    def do_nothing(*a):
        return None
    
    quaters = [GasLaw, Concentration]
    
    class MyApp(App):
        def build(self):
            scr = HomeScreen(ScreenManager(), quaters)
            scr.on_button = do_nothing
            return scr
        
    app = MyApp()
    app.run()
    
    
    
    pass