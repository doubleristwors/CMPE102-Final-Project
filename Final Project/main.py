from textual.app import App
from screens import MenuScreen, DATA_PATH
from textual.binding import Binding
from address_book import AddressBook


class MainApp(App):
    CSS_PATH = "style.tcss"
    BINDINGS = [Binding(key="q", action="quit", description="Quit the app")]

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.book = AddressBook(DATA_PATH)

    def on_mount(self) -> None:
        self.push_screen(MenuScreen())
        self.title = "Address Book.py"
        self.sub_title = "A CMPE 102 Final Project"


if __name__ == "__main__":
    app = MainApp(ansi_color=True)
    app.run()
