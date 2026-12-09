from textual.app import App
from app.screens import MenuScreen
import app.constants as const
from textual.binding import Binding
from app.logic import Actions


class AddressBook(App):
    CSS_PATH = "style.tcss"
    NOTIFICATION_TIMEOUT = 2
    BINDINGS = [Binding(key="q", action="quit", description="Quit the app")]

    def __init__(self, **kwargs):
        super().__init__(ansi_color=True, **kwargs)
        self.book = Actions(const.DATA_PATH)

    def on_mount(self) -> None:
        self.push_screen(MenuScreen())
        self.title = "Address Book.py"
        self.sub_title = "A CMPE 102 Final Project"


if __name__ == "__main__":
    app = AddressBook()
    app.run()
