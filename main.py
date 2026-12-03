from textual import events
from textual.app import App, ComposeResult
from textual.binding import Binding
from textual.containers import Container, Horizontal
from textual.widgets import Button, Footer, Header, Static
from pathlib import Path

TITLE_PATH = Path(__file__).parent / "title.txt"
MIN_W = 100
MIN_H = 40


class TestApp(App):
    CSS_PATH = "style.tcss"
    BINDINGS = [Binding(key="q", action="quit", description="Quit the app")]

    def on_resize(self, event: events.Resize) -> None:
        w, h = event.size
        too_small = w < MIN_W or h < MIN_H
        self.screen.set_class(too_small, "too-small")

        if too_small:
            wc = "red" if w < MIN_W else "green"
            hc = "red" if h < MIN_H else "green"
            self.query_one("#warning", Static).update(
                f"Terminal size too small:\n"
                f"Width = [{wc}]{w}[/] Height = [{hc}]{h}[/]\n\n"
                f"Needed for current config:\n"
                f"Width = {MIN_W} Height = {MIN_H}"
            )

    def compose(self) -> ComposeResult:
        yield Static(id="warning")
        # Display Header and Footer
        yield Header()
        yield Footer()

        # Title Ascii
        title_text = TITLE_PATH.read_text(encoding="utf-8")
        yield Static(f"[#E0AF68]{title_text}[/]", id="title")

        # Main Menu
        yield Container(
            Button("[#E0AF68 bold]1:[/] Add Contact"),
            Button("[#E0AF68 bold]2:[/] Edit Contact"),
            Button("[#E0AF68 bold]3:[/] View Contacts"),
            Button("[#E0AF68 bold]4:[/] Search Address Book"),
            classes="buttons",
        )

    def on_mount(self) -> None:
        self.title = "Address Book.py"
        self.sub_title = "A CMPE 102 Final Project"


if __name__ == "__main__":
    app = TestApp(ansi_color=True)
    app.run()
