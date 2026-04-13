from shellebrate import Application

from .windows.main_window import MainWindow


class About(Application):
    NAME = 'About'
    ICON = '🐚'

    def launch(self) -> None:
        self.spawn_window(MainWindow)
