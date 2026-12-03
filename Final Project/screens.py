from pathlib import Path

from textual import events
from textual.screen import Screen
from textual.app import ComposeResult
from textual.containers import Container
from textual.widgets import Button, Footer, Header, Static


TITLE_PATH = Path(__file__).parent / "title.txt"
MIN_W = 100
MIN_H = 40


class BaseScreen(Screen):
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


class MenuScreen(BaseScreen):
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
            Button("[#E0AF68 bold]1:[/] Add Contact", id="add_contact"),
            Button("[#E0AF68 bold]2:[/] Edit Contact", id="edit_contact"),
            Button("[#E0AF68 bold]3:[/] View Contacts", id="view_ontact"),
            Button("[#E0AF68 bold]4:[/] Search Address Book", id="search_contact"),
            classes="buttons",
        )

        def on_button_pressed(self, event: Button.Pressed) -> None:
            if event.button.id == "add_contact":
                self.app.push_screen(AboutScreen())

            elif event.button.id == "edit_contact":
                self.app.push_screen(EditScreen())

            elif event.button.id == "view_ontact":
                self.app.push_screen(ViewScreen())

            elif event.button.id == "search_contact":
                self.app.push_screen(SerachScreen())


class AboutScreen(BaseScreen):
    def compose(self) -> ComposeResult:
        yield Header()
        yield Static("About page")
        yield Button("Back", id="back")
        yield Footer()

    def on_button_pressed(self, event: Button.Pressed) -> None:
        if event.button.id == "back":
            self.app.pop_screen()  # return to the previous page


class EditScreen(BaseScreen):
    pass


class ViewScreen(BaseScreen):
    pass


class SerachScreen(BaseScreen):
    pass
