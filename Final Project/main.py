from textual.app import App
from screens import MenuScreen
from textual.binding import Binding


class MainApp(App):
    CSS_PATH = "style.tcss"
    BINDINGS = [Binding(key="q", action="quit", description="Quit the app")]

    def on_mount(self) -> None:
        self.push_screen(MenuScreen())
        self.title = "Address Book.py"
        self.sub_title = "A CMPE 102 Final Project"


if __name__ == "__main__":
    app = MainApp(ansi_color=True)
    app.run()
