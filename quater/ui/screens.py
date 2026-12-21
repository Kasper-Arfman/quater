"""The menu and the calculator screen."""

from collections.abc import Iterable
from pathlib import Path

from kivy.lang import Builder
from kivy.properties import BooleanProperty, ObjectProperty, StringProperty
from kivy.uix.screenmanager import Screen

from quater.calculator import CalculationError, Calculator
from quater.ui.widgets import TouchableRow, VariableCard


class CalculatorTile(TouchableRow):
    calculator: Calculator = ObjectProperty()


class HomeScreen(Screen):
    """Lists the calculators."""

    __events__ = ("on_open",)

    def __init__(self, calculators: Iterable[Calculator], **kwargs):
        super().__init__(**kwargs)
        for calculator in calculators:
            tile = CalculatorTile(calculator=calculator)
            tile.bind(on_release=lambda tile: self.dispatch("on_open", tile.calculator))
            self.ids.tiles.add_widget(tile)

    def on_open(self, calculator: Calculator):
        """Called when the user picks a calculator."""


class CalculatorScreen(Screen):
    """Solves one equation for whichever variable the user selects."""

    __events__ = ("on_back",)

    calculator: Calculator = ObjectProperty()
    target: VariableCard = ObjectProperty()
    outdated = BooleanProperty(False)  # inputs changed since the target was last solved
    message = StringProperty()

    def __init__(self, calculator: Calculator, **kwargs):
        super().__init__(calculator=calculator, **kwargs)
        self.cards = {variable.key: VariableCard(variable) for variable in calculator.variables}
        for card in self.cards.values():
            card.bind(on_select=self.select, on_edit=self.invalidate, on_submit=self.solve)
            self.ids.cards.add_widget(card)
        self.select(self.cards[calculator.target])

    def select(self, card: VariableCard):
        """Choose which variable to solve for."""
        self.commit()
        for other in self.cards.values():
            other.is_target = other is card
        self.target = card
        self.message = ""

    def invalidate(self, *_):
        self.outdated = True
        self.message = ""

    def on_outdated(self, *_):
        for card in self.cards.values():
            card.outdated = self.outdated

    def commit(self):
        for card in self.cards.values():
            card.commit()

    def solve(self, *_):
        self.commit()
        values = {key: card.si_value for key, card in self.cards.items()}
        try:
            result = self.calculator.solve(self.target.variable.key, values)
        except CalculationError as error:
            self.outdated = True
            self.message = str(error)
            return
        self.target.show(result)
        self.outdated = False
        self.message = ""

    def on_back(self):
        """Called when the user wants to return to the menu."""


Builder.load_file(str(Path(__file__).with_name("screens.kv")))
