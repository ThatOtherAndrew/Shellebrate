from textual.app import ComposeResult

from shellebrate import Window
from ..widgets.calculator import Calculator


class CalculatorWindow(Window):
    WIDTH = 42
    HEIGHT = 30

    def content(self) -> ComposeResult:
        yield Calculator()
