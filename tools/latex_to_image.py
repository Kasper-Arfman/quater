import matplotlib.pyplot as plt
import matplotlib
from matplotlib.backends.backend_agg import FigureCanvasAgg as FigureCanvas
from matplotlib.text import Text
from matplotlib.axes import Axes
# from math import ceil

matplotlib.rcParams['mathtext.fontset'] = 'cm'

def build_image(math_expr: str, file_path: str):
    if not math_expr.startswith('$'):  math_expr = '$' + math_expr
    if not math_expr.endswith('$'):  math_expr = math_expr + '$'

    # Hardcoded variables, don't change these
    # BUG: dots of i fall off. Add a small margin to fix   
    dpi = 200
    fontsize = 11
    dw, dh = 0.05, 0.05

    # Dummy figure to measure text size
    fig = plt.figure(dpi=dpi)
    ax: Axes = fig.add_axes([0, 0, 1, 1])  # fill entire figure
    text = Text(0.5, 0.5, math_expr, fontsize=fontsize, ha='center', va='center')
    ax.add_artist(text)
    ax.axis('off')

    # Measure text size
    canvas = FigureCanvas(fig)
    canvas.draw()  # force reddraw just in case
    bbox = text.get_window_extent(renderer=canvas.get_renderer())
    w = bbox.width / dpi
    h = bbox.height / dpi

    # Redraw using correct figure size
    plt.close(fig)
    fig = plt.figure(figsize=(w+dw, h+dh), dpi=dpi)
    ax = fig.add_axes([0, 0, 1, 1])  # prevents padding messing up alignment
    ax.axis('off')
    ax.text(0.5, 0.5, math_expr, fontsize=fontsize, ha='center', va='center')

    plt.savefig(file_path, dpi=dpi, pad_inches=0)
    return