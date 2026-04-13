from textual.app import ComposeResult

from shellebrate import Window
from ..widgets.quickstart import Quickstart


class MainWindow(Window):
    WIDTH = 80
    HEIGHT = 25

    def content(self) -> ComposeResult:
        yield Quickstart()
