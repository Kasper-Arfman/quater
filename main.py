"""Application entry point (Buildozer requires this file to be named main.py)."""

from kivy.config import Config
from kivy.utils import platform


def main() -> None:
    if platform != "android":
        # Mimic a phone. This only takes effect before the window is created.
        Config.set("graphics", "width", "390")
        Config.set("graphics", "height", "844")
        Config.set("input", "mouse", "mouse,disable_multitouch")

    from quater.ui.app import QuaterApp  # importing Kivy widgets opens the window

    QuaterApp().run()


if __name__ == "__main__":
    main()
