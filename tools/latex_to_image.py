"""Render a LaTeX equation to a tightly cropped image.

Usage: pip install matplotlib && python tools/latex_to_image.py "m = M c V" equation.png
"""

import sys

from matplotlib import rc_context
from matplotlib.figure import Figure

DPI = 200
FONT_SIZE = 11
MARGIN = 0.025  # inch; without it, the dots of an "i" are cut off


def build_image(equation: str, path: str) -> None:
    with rc_context({"mathtext.fontset": "cm"}):
        figure = Figure(dpi=DPI)
        figure.text(0.5, 0.5, f"${equation.strip('$')}$", fontsize=FONT_SIZE)
        figure.savefig(path, bbox_inches="tight", pad_inches=MARGIN)


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    build_image(*sys.argv[1:])
