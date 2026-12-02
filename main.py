from textual.app import App, ComposeResult
from textual.containers import Container, Horizontal
from textual.widgets import Footer, Header, Static
from pathlib import Path

TITLE_PATH = Path(__file__).parent / "title.txt"


class TestApp(App):
    CSS_PATH = "style.tcss"

    def compose(self) -> ComposeResult:
        title_text = TITLE_PATH.read_text(encoding="utf-8")
        yield Header()
        yield Footer()
        yield Static(f"[#E0AF68]{title_text}[/]", id="title")


if __name__ == "__main__":
    app = TestApp(ansi_color=True)
    app.run()
