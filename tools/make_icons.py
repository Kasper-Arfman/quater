"""Draw the app icon: a "Q" made of four quarters, one of which is being solved for.

Usage: pip install pillow && python tools/make_icons.py
"""

from pathlib import Path

from PIL import Image, ImageDraw

ASSETS = Path(__file__).resolve().parent.parent / "assets"
BACKGROUND = "#10233A"
QUARTER_COLORS = ("#34D399", "#22D3EE", "#1FB6D1", "#1A93AD")
SIZE = 512
OVERSAMPLING = 4


def draw_logo(scale: float, background: str | None = None) -> Image.Image:
    """Draw the logo with its ring spanning ``scale`` of the image width."""
    size = SIZE * OVERSAMPLING
    image = Image.new("RGBA", (size, size), background or (0, 0, 0, 0))
    draw = ImageDraw.Draw(image)
    center, radius = size / 2, size * scale / 2
    thickness = radius * 0.36
    box = [center - radius, center - radius, center + radius, center + radius]

    for i, color in enumerate(QUARTER_COLORS):
        start = -90 + 90 * i
        draw.arc(box, start + 5, start + 85, fill=color, width=round(thickness))

    # The tail of the Q points out of the bottom right quarter
    tail = [(center + radius * f, center + radius * f) for f in (0.3, 0.92)]
    draw.line(tail, fill="#F1F5F9", width=round(thickness * 0.62))
    for x, y in tail:
        r = thickness * 0.31
        draw.ellipse([x - r, y - r, x + r, y + r], fill="#F1F5F9")
    return image.resize((SIZE, SIZE), Image.Resampling.LANCZOS)


if __name__ == "__main__":
    draw_logo(0.68, BACKGROUND).save(ASSETS / "icon.png")
    # Android crops adaptive icons to a shape; only the central 61% is always visible
    draw_logo(0.5).save(ASSETS / "icon_foreground.png")
    Image.new("RGB", (SIZE, SIZE), BACKGROUND).save(ASSETS / "icon_background.png")
    draw_logo(0.4).save(ASSETS / "presplash.png")
