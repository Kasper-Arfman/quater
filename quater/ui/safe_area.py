"""Keep content clear of the system bars.

Apps that target Android 15 or later always draw edge to edge, so the status bar,
navigation bar and camera cutout overlap the window unless the app makes room for them.
"""

from kivy.clock import Clock
from kivy.core.window import Window
from kivy.uix.boxlayout import BoxLayout
from kivy.utils import platform

ANDROID_15 = 35


def system_bar_insets() -> tuple[int, int, int, int]:
    """Obscured pixels at the (left, top, right, bottom) of the window."""
    if platform != "android":
        return 0, 0, 0, 0

    from jnius import autoclass

    if autoclass("android.os.Build$VERSION").SDK_INT < ANDROID_15:
        return 0, 0, 0, 0  # the system already keeps the window between the bars

    activity = autoclass("org.kivy.android.PythonActivity").mActivity
    window_insets = activity.getWindow().getDecorView().getRootWindowInsets()
    if window_insets is None:  # not attached to the screen yet
        return 0, 0, 0, 0
    kind = autoclass("android.view.WindowInsets$Type")
    insets = window_insets.getInsets(kind.systemBars() | kind.displayCutout())
    return insets.left, insets.top, insets.right, insets.bottom


class SafeArea(BoxLayout):
    """A root layout whose padding follows the system bars."""

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self._update = Clock.create_trigger(self._apply_insets)
        Window.bind(on_resize=lambda *_: self._update())
        self._update()
        # Insets may arrive slightly after the first frame, without a resize event.
        Clock.schedule_once(self._apply_insets, 0.5)

    def _apply_insets(self, *_):
        self.padding = system_bar_insets()
