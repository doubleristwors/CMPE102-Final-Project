from textual.app import App, ComposeResult
from textual.screen import Screen
from textual.widgets import Button, Footer, Header, Static


class HomeScreen(Screen):
    def compose(self) -> ComposeResult:
        yield Header()
        yield Static("Home page")
        yield Button("Go to About", id="go_about")
        yield Footer()

    def on_button_pressed(self, event: Button.Pressed) -> None:
        if event.button.id == "go_about":
            self.app.push_screen(AboutScreen())  # open the next page


class AboutScreen(Screen):
    def compose(self) -> ComposeResult:
        yield Header()
        yield Static("About page")
        yield Button("Back", id="back")
        yield Footer()

    def on_button_pressed(self, event: Button.Pressed) -> None:
        if event.button.id == "back":
            self.app.pop_screen()  # return to the previous page


class DemoApp(App):
    def on_mount(self) -> None:
        self.push_screen(HomeScreen())  # first page shown on startup


if __name__ == "__main__":
    DemoApp().run()
