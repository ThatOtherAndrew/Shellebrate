from shellebrate import Application

from .windows.main_window import MainWindow


class About(Application):
    NAME = 'Quickstart'
    ICON = '⚡'

    def launch(self) -> None:
        self.spawn_window(MainWindow)
