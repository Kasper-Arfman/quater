"""Drives the real widgets. Needs a display; on a headless machine, use xvfb-run."""

import pytest
from kivy.base import EventLoop

from quater import units as u
from quater.calculators import CALCULATORS, CONCENTRATION, DILUTION
from quater.ui.app import ESCAPE, HOME, QuaterApp
from quater.ui.screens import CalculatorScreen
from quater.ui.widgets import UnitPicker
from tests.helpers import unit


@pytest.fixture(scope="module", autouse=True)
def window():
    EventLoop.ensure_window()


@pytest.fixture
def screen():
    return CalculatorScreen(CONCENTRATION)


def type_number(card, text):
    number = card.ids.number
    number.focus = True
    for character in text:
        number.insert_text(character)
    number.focus = False


def shown(card):
    return card.ids.number.text


def test_solves_the_readme_example(screen):
    cards = screen.cards
    screen.select(cards["c"])
    for key, symbol, text in [
        ("m", "ng", "60"),
        ("M", "bp", "200"),
        ("V", "µL", "1"),
    ]:
        cards[key].change_unit(unit(symbol))
        type_number(cards[key], text)
    cards["c"].change_unit(unit("nM"))
    screen.solve()
    assert shown(cards["c"]) == "461.54"


def test_changing_unit_converts_the_value(screen):
    card = screen.cards["V"]
    type_number(card, "1,5")
    card.change_unit(unit("µL"))
    assert shown(card) == "1\u2009500"


def choose(picker, value):
    options = [*picker.ids.prefixes.children, *picker.ids.units.children]
    option = next(option for option in options if option.value == value)
    assert not option.disabled
    option.dispatch("on_release")


def test_unit_picker_combines_prefix_and_unit(screen):
    card = screen.cards["V"]
    picker = card.pick_unit()
    choose(picker, u.MICRO)
    assert card.unit.symbol == "µL"
    assert shown(card) == "500\u2009000"

    choose(picker, u.GALLON)  # doesn't take prefixes, so the prefix is dropped
    assert card.unit.symbol == "gal"
    enabled = [option.value for option in picker.ids.prefixes.children if not option.disabled]
    assert enabled == [u.NO_PREFIX]

    choose(picker, u.LITER)
    choose(picker, u.MILLI)
    assert card.unit.symbol == "mL"
    assert shown(card) == "500"
    picker.dismiss(animation=False)


def test_unit_picker_keeps_a_suitable_prefix():
    picker = UnitPicker("Mass concentration", unit("ng/µL"))
    choose(picker, u.GRAM_PER_MILLILITER)
    assert picker.unit.symbol == "ng/mL"


def test_unit_picker_hides_prefixes_when_there_are_none():
    assert not UnitPicker("Temperature", unit("K")).has_prefixes
    assert UnitPicker("Volume", unit("L")).has_prefixes


def test_deleting_characters_updates_the_value(screen):
    card = screen.cards["V"]
    card.ids.number.focus = True
    card.ids.number.insert_text("25")
    card.ids.number.do_backspace()
    card.commit()
    assert unit("mL").from_si(card.si_value) == pytest.approx(2)


def test_abandoned_edit_restores_the_previous_value(screen):
    card = screen.cards["V"]
    type_number(card, "")
    assert shown(card) == "500"
    type_number(card, "-")
    assert shown(card) == "500"
    assert not screen.outdated


def test_invalid_characters_are_ignored(screen):
    card = screen.cards["V"]
    type_number(card, "1a.2.3")
    assert shown(card) == "1.23"


def test_result_is_marked_outdated_until_solved(screen):
    type_number(screen.cards["V"], "250")
    assert screen.target.outdated
    screen.solve()
    assert not screen.target.outdated


def test_errors_are_shown_and_cleared():
    screen = CalculatorScreen(DILUTION)
    type_number(screen.cards["V1"], "0")
    screen.solve()
    assert "divide by zero" in screen.message
    type_number(screen.cards["V1"], "2")
    assert screen.message == ""


def test_only_the_target_is_locked(screen):
    screen.select(screen.cards["V"])
    assert [key for key, card in screen.cards.items() if card.ids.number.disabled] == ["V"]


def test_navigation():
    app = QuaterApp()
    app.build()
    assert app.screens.current == HOME
    for calculator in CALCULATORS:
        app.open(calculator)
        assert app.screens.current == calculator.name
        assert app._on_keyboard(None, ESCAPE)
        assert app.screens.current == HOME
    assert not app._on_keyboard(None, ESCAPE)  # from the menu, Escape closes the app


def test_number_is_drawn_in_a_visible_color(screen):
    """Kivy draws text in whichever color the canvas was last set to."""
    from kivy.graphics import Color

    for card in screen.cards.values():
        colors = [i for i in card.ids.number.canvas.before.children if isinstance(i, Color)]
        assert colors[-1].a > 0
