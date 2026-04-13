from shellebrate import Application

from .windows.main_window import CalculatorWindow


class Themes(Application):
    NAME = 'Calculator'
    ICON = '🔢'

    def launch(self) -> None:
        self.spawn_window(CalculatorWindow)
