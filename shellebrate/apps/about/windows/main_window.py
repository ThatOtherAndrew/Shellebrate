from textual.app import ComposeResult

from shellebrate import Window
from ..widgets.markdown import WelcomeMarkdown


class MainWindow(Window):
    TITLE = 'Welcome to Shellebrate!'
    WIDTH = 80
    HEIGHT = 25

    def content(self) -> ComposeResult:
        yield WelcomeMarkdown()
