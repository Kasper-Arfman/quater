"""The application: builds the screens and navigates between them."""

from kivy.app import App
from kivy.core.window import Window
from kivy.lang import Builder
from kivy.uix.screenmanager import ScreenManager

from quater.calculator import Calculator
from quater.calculators import CALCULATORS
from quater.ui.safe_area import SafeArea
from quater.ui.screens import CalculatorScreen, HomeScreen

HOME = "home"
ESCAPE = 27  # also the Android back button

Builder.load_string("""
#:import theme quater.ui.theme

<Root>:
    canvas.before:
        Color:
            rgba: 1, 1, 1, 1
        Rectangle:
            pos: self.pos
            size: self.size
            texture: theme.BACKGROUND_GRADIENT
""")


class Root(SafeArea):
    pass


class QuaterApp(App):
    title = "Quater"
    icon = "assets/icon.png"

    def build(self) -> Root:
        Window.softinput_mode = "below_target"  # keep the focused field above the keyboard
        Window.bind(on_keyboard=self._on_keyboard)

        self.screens = ScreenManager()
        home = HomeScreen(CALCULATORS, name=HOME)
        home.bind(on_open=lambda _, calculator: self.open(calculator))
        self.screens.add_widget(home)
        for calculator in CALCULATORS:
            screen = CalculatorScreen(calculator, name=calculator.name)
            screen.bind(on_back=lambda _: self.go_home())
            self.screens.add_widget(screen)

        root = Root()
        root.add_widget(self.screens)
        return root

    def open(self, calculator: Calculator) -> None:
        self.screens.transition.direction = "left"
        self.screens.current = calculator.name

    def go_home(self) -> None:
        self.screens.current_screen.commit()
        self.screens.transition.direction = "right"
        self.screens.current = HOME

    def on_pause(self) -> bool:
        return True  # keep the entered values when the user switches apps

    def _on_keyboard(self, _window, key: int, *_) -> bool:
        """Go back to the menu; from there, let Kivy close the app."""
        if key == ESCAPE and self.screens.current != HOME:
            self.go_home()
            return True
        return False
