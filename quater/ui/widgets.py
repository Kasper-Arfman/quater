"""Reusable building blocks for the screens."""

from pathlib import Path

from kivy.lang import Builder
from kivy.properties import BooleanProperty, ObjectProperty, StringProperty
from kivy.uix.behaviors import ButtonBehavior
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.modalview import ModalView
from kivy.uix.textinput import TextInput

from quater.calculator import Variable
from quater.numbers import format_number, is_partial_number, normalize, parse_number
from quater.units import NO_PREFIX, Prefix, Unit, prefixes_of, units_of


class TouchableRow(ButtonBehavior, BoxLayout):
    """A layout that can be pressed like a button."""


class NumberInput(TextInput):
    """A text field that accepts only numbers.

    Focusing it clears the field for quick entry. Leaving it without a valid number
    brings the previous one back, so the field never ends up empty.
    """

    __events__ = ("on_number",)

    _previous_text = ""

    def insert_text(self, substring, from_undo=False):
        if not from_undo:
            substring = normalize(substring)
            cursor = self.cursor_index()
            if not is_partial_number(self.text[:cursor] + substring + self.text[cursor:]):
                return
        super().insert_text(substring, from_undo)

    def on_focus(self, _, focused):
        if focused:
            self._previous_text = self.hint_text = self.text
            self.text = ""
            return
        self.hint_text = ""
        if parse_number(self.text) is None:
            self.text = self._previous_text
        elif self.text != self._previous_text:
            self.dispatch("on_number", parse_number(self.text))

    def on_number(self, value: float):
        """Called when the user has entered a new number."""


class PickerOption(TouchableRow):
    """One choice in a column of the unit picker."""

    symbol = StringProperty()
    name = StringProperty()
    selected = BooleanProperty(False)
    value: Prefix | Unit = ObjectProperty()


class UnitPicker(ModalView):
    """A dialog to compose a unit from a prefix and a base unit.

    ``unit`` follows the user's choices, so changes can be shown while it is open.
    """

    title = StringProperty()
    unit: Unit = ObjectProperty()
    has_prefixes = BooleanProperty(False)

    def __init__(self, title: str, unit: Unit):
        prefixes = prefixes_of(unit.dimension)
        super().__init__(title=title, unit=unit, has_prefixes=len(prefixes) > 1)
        for prefix in prefixes:
            option = PickerOption(symbol=prefix.symbol or "–", name=prefix.name, value=prefix)
            option.bind(on_release=lambda option: self._choose_prefix(option.value))
            self.ids.prefixes.add_widget(option)
        for base in units_of(unit.dimension):
            option = PickerOption(symbol=base.base_symbol, name=base.name, value=base)
            option.bind(on_release=lambda option: self._choose_base(option.value))
            self.ids.units.add_widget(option)
        self.bind(unit=self._refresh)
        self._refresh()

    def _choose_prefix(self, prefix: Prefix):
        self.unit = self.unit.with_prefix(prefix)

    def _choose_base(self, base: Unit):
        """Switch to another unit, keeping the prefix if it suits that unit."""
        prefix = self.unit.prefix
        self.unit = base.with_prefix(prefix) if base.accepts(prefix) else base

    def _refresh(self, *_):
        for option in self.ids.prefixes.children:
            option.selected = option.value == self.unit.prefix
            option.disabled = not self.unit.accepts(option.value)
        for option in self.ids.units.children:
            option.selected = option.value == self.unit.with_prefix(NO_PREFIX)


class VariableCard(BoxLayout):
    """Shows one variable: its value, its unit, and whether it is being solved for."""

    __events__ = ("on_select", "on_edit", "on_submit")

    variable: Variable = ObjectProperty()
    unit: Unit = ObjectProperty()
    is_target = BooleanProperty(False)
    outdated = BooleanProperty(False)

    def __init__(self, variable: Variable, **kwargs):
        super().__init__(variable=variable, unit=variable.unit, **kwargs)
        self.show(variable.default_si)

    def show(self, si_value: float):
        self.si_value = si_value
        self.ids.number.text = format_number(self.unit.from_si(si_value))

    def edit(self, value: float):
        self.si_value = self.unit.to_si(value)
        self.dispatch("on_edit")

    def commit(self):
        """Finish any edit in progress."""
        self.ids.number.focus = False

    def pick_unit(self) -> UnitPicker:
        self.commit()
        picker = UnitPicker(self.variable.name, self.unit)
        picker.bind(unit=lambda _, unit: self.change_unit(unit))
        picker.open()
        return picker

    def change_unit(self, unit: Unit):
        """Express the same quantity in another unit."""
        self.unit = unit
        self.show(self.si_value)

    def on_select(self):
        """Called when the user picks this variable to solve for."""

    def on_edit(self):
        """Called when the user has changed the value."""

    def on_submit(self):
        """Called when the user presses enter."""


Builder.load_file(str(Path(__file__).with_name("widgets.kv")))
