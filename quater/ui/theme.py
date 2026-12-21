"""Colors and fonts shared by all layouts."""

from kivy.graphics.texture import Texture
from kivy.utils import get_color_from_hex as rgba

BACKGROUND_TOP = rgba("#10233A")
BACKGROUND_BOTTOM = rgba("#070C16")
SURFACE = rgba("#FFFFFF0F")
SURFACE_PRESSED = rgba("#FFFFFF24")
OUTLINE = rgba("#FFFFFF1F")
FIELD = rgba("#00000047")
DIALOG = rgba("#14233A")

TEXT = rgba("#F1F5F9")
TEXT_MUTED = rgba("#94A3B8")
TEXT_ON_ACCENT = rgba("#04201C")

TEAL = rgba("#22D3EE")
GREEN = rgba("#34D399")
GREEN_SURFACE = rgba("#34D39924")
ERROR = rgba("#FCA5A5")

# Kivy's default font lacks subscripts, angle brackets and the superscript minus.
SYMBOL_FONT = "DejaVuSans"


def _gradient(start: list[float], end: list[float], *, vertical: bool) -> Texture:
    """A strip of colors that the GPU stretches into a smooth gradient."""
    steps = 64
    pixels = bytes(
        round(255 * (a + (b - a) * i / (steps - 1)))
        for i in range(steps)
        for a, b in zip(start, end, strict=True)
    )
    texture = Texture.create(size=(1, steps) if vertical else (steps, 1), colorfmt="rgba")
    texture.blit_buffer(pixels, colorfmt="rgba", bufferfmt="ubyte")
    texture.wrap = "clamp_to_edge"
    return texture


BACKGROUND_GRADIENT = _gradient(BACKGROUND_BOTTOM, BACKGROUND_TOP, vertical=True)
ACCENT_GRADIENT = _gradient(TEAL, GREEN, vertical=False)
