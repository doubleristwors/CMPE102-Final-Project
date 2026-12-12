from typing import cast, TYPE_CHECKING
from . import constants as const

if TYPE_CHECKING:
    from .logic import Actions
    from main import AddressBook
from textual import events, on
from textual.screen import Screen
from textual.app import ComposeResult
from textual.containers import Container, Center, Horizontal, Vertical
from textual.binding import Binding
from textual.widgets import (
    Button,
    Footer,
    Header,
    Static,
    Input,
    Label,
    Select,
    DataTable,
    ContentSwitcher,
)


# ---- UI helpers ----
def load_art(art_id):
    """Uses an ID to get the file for the ascii art,
    ex: id = title -> const.ASCII_DIR / title.txt"""
    path = const.ASCII_DIR / f"{art_id}.txt"
    try:
        return path.read_text(encoding="utf-8")
    except FileNotFoundError:
        return f"[missing art: {art_id}]"


def art_widget(art_id, color="ansi_yellow"):
    """Uses an ID for both the Static widget's
    id and id for loading its art to reduce redundancy
    of typing the id twice. Color defaults to ansi_yellow"""
    return Static(f"[{color}]{load_art(art_id)}[/]", id=art_id, classes="ascii_title")


def button_label(index: int, button_label: str, default_id=None) -> Button:
    """Function for creating the button content, purpose?
    avoid redundancy with having to retype the color, the number, then etc.
    BUT if id is to be different the button content, ID can be manually typed"""
    if default_id is None:
        default_id = button_label
    return Button(f"[ansi_yellow bold]{index}:[/] {button_label.title()}", id="_".join(default_id.split(" ")))


# ---- Screen classes ----
class BaseScreen(Screen):
    """Base class for every screen in the app.

    Gives each screen access to the shared address book through
    ``self.book`` and checks that the terminal is big enough to
    display the widgets correctly.

    If the terminal is smaller than ``const.MIN_W`` x ``const.MIN_H``,
    the screen gets the ``too-small`` CSS class and a warning message
    is shown in the ``#warning`` widget. Each subclass must include a
    ``Static(id="warning")`` in its ``compose()`` for this to work.
    """

    BINDINGS = [
        Binding(key="up", action="go_up", description="Up"),
        Binding(key="down", action="go_down", description="Down"),
        Binding(key="left", action="go_left", description="Left"),
        Binding(key="right", action="go_right", description="Right"),
        Binding(key="tab", action="app.focus_next", description="Next", key_display="Tab"),
        Binding(key="escape", action="unfocus", description="Unfocus", priority=True),
    ]

    def action_go_up(self) -> None:
        self.focus_previous()

    def action_go_down(self) -> None:
        self.focus_next()

    def action_go_left(self) -> None:
        self.focus_previous()

    def action_go_right(self) -> None:
        self.focus_next()

    @property
    def book(self) -> Actions:
        return cast("AddressBook", self.app).book

    def on_resize(self, event: events.Resize) -> None:
        w, h = event.size
        too_small = w < const.MIN_W or h < const.MIN_H
        self.screen.set_class(too_small, "too-small")

        if too_small:
            wc = "red" if w < const.MIN_W else "green"
            hc = "red" if h < const.MIN_H else "green"
            self.query_one("#warning", Static).update(
                f"Terminal size too small:\n"
                f"Width = [{wc}]{w}[/] Height = [{hc}]{h}[/]\n\n"
                f"Needed for current config:\n"
                f"Width = {const.MIN_W} Height = {const.MIN_H}"
            )


class QuietInput(Input):
    """Prevents the User from pressing Enter to submit in an input box"""

    async def action_submit(self) -> None:
        pass


class MenuScreen(BaseScreen):
    """Main menu shown when the app starts.

    Displays the title and ASCII art with two buttons: "Open Table",
    which pushes ``TableScreen`` onto the screen stack, and "Quit",
    which closes the app.
    """

    def compose(self) -> ComposeResult:
        yield Static(id="warning")
        # Display Header and Footer
        yield Header()
        yield Footer()
        # Title Ascii
        yield art_widget("title")
        with Center():
            # Ascii art
            with Horizontal(classes="logo"):
                yield art_widget("logo1", "ansi_yellow")
                yield art_widget("logo2", "ansi_blue")
        # Main Menu
        with Container(classes="buttons"):
            yield button_label(1, "Open Table", "table_screen")
            yield button_label(2, "quit")

    def on_button_pressed(self, event: Button.Pressed) -> None:
        if event.button.id == "table_screen":
            self.app.push_screen(TableScreen())
        if event.button.id == "quit":
            self.app.exit()


class TableScreen(BaseScreen):
    """Screen for viewing and managing the contacts in the address book.

    Shows every contact in a ``DataTable`` and uses a ``ContentSwitcher``
    to swap the area below it between four panels: the main actions
    menu, "Add", "Edit", and "Delete". Add, edit, and delete inputs are
    validated through ``self.book`` before anything changes, and the
    contacts are saved and the table is rebuilt after every successful
    change. The table also rebuilds when the terminal is resized so the
    column widths fit.

    The "Back" button on the actions panel returns to ``MenuScreen``.
    """

    def compose(self) -> ComposeResult:
        """Build the screen's widgets.

        Yields the contact table, then a ``ContentSwitcher`` holding four
        panels: ``actions`` (search bar and main buttons), ``add_menu``,
        ``edit_menu``, and ``delete_menu``.
        """
        yield Header()
        yield Footer()
        yield Static(id="warning")
        # Table
        yield Container(DataTable(), id="data_table_container")

        # Menu Content
        with ContentSwitcher(initial="actions"):
            # Main Menu, all actions and search bar
            with Container(id="actions", classes="menu"):
                # Title Ascii
                yield art_widget("actions")
                with Container(id="search_bar"):
                    yield Label("Search for User?")
                    with Horizontal(classes="search_field"):
                        yield Input(placeholder="Ex. John", id="search_input")
                        yield Select(
                            const.SEARCH_OPTIONS,
                            prompt="Search Option",
                            allow_blank=False,
                            id="search_type",
                        )
                with Horizontal(classes="buttons"):
                    yield button_label(1, "add user")
                    yield button_label(2, "edit user")
                    yield button_label(3, "delete user")
                    yield button_label(4, "back")

            # Add Menu, for creating new users in the table
            with Container(id="add_menu", classes="menu buttons submenu"):
                # Title Ascii
                yield art_widget("adduser")
                with Center():
                    with Horizontal(classes="user_inputs"):
                        with Vertical():
                            yield Label("First Name:")
                            yield QuietInput(placeholder="Ex. John", id="add_fname")
                        with Vertical():
                            yield Label("Last Name:")
                            yield QuietInput(placeholder="Ex. Doe", id="add_lname")
                        with Vertical():
                            yield Label("Address:")
                            yield QuietInput(placeholder="Ex. 123 Maple St.", id="add_address")
                        with Vertical():
                            yield Label("Contact No.:")
                            yield QuietInput(placeholder="Ex. 09758767328", id="add_contactno")
                with Center():
                    yield button_label(1, "submit", "add_submit")
                    yield button_label(2, "back", "sub_back")

            # Edit Menu, for editing users in the table
            with Container(id="edit_menu", classes="menu buttons submenu"):
                # Title Ascii
                yield art_widget("edituser")
                with Center():
                    with Horizontal(classes="user_inputs"):
                        with Vertical():
                            yield Label("Index:")
                            yield Select(
                                [(str(i), str(i)) for i in range(1, len(self.book.items) + 1)],
                                prompt="Index",
                                allow_blank=True,
                                disabled=not self.book.items,
                                id="edit_index",
                                classes="index_select",
                            )
                        with Vertical():
                            yield Label("First Name:")
                            yield QuietInput(placeholder="Ex. John", id="edit_fname")
                        with Vertical():
                            yield Label("Last Name:")
                            yield QuietInput(placeholder="Ex. Doe", id="edit_lname")
                        with Vertical():
                            yield Label("Address:")
                            yield QuietInput(placeholder="Ex. 123 Maple St.", id="edit_address")
                        with Vertical():
                            yield Label("Contact No.:")
                            yield QuietInput(placeholder="Ex. 09758767328", id="edit_contactno")
                with Center():
                    yield button_label(1, "submit", "edit_submit")
                    yield button_label(2, "back", "sub_back")

            # Delete User Menu, for deleting users
            with Container(id="delete_menu", classes="menu buttons submenu"):
                # Title Ascii
                yield art_widget("deleteuser")
                with Center():
                    with Horizontal(classes="user_inputs"):
                        with Vertical():
                            yield Label("Index:")
                            with Center():
                                yield Select(
                                    [(str(i), str(i)) for i in range(1, len(self.book.items) + 1)],
                                    prompt="Index",
                                    allow_blank=True,
                                    disabled=not self.book.items,
                                    id="del_index",
                                    classes="index_select",
                                )
                with Center():
                    yield Button("[ansi_yellow bold]1:[/] Submit", id="delete_submit")
                    yield Button("[ansi_yellow bold]2:[/] Back", id="sub_back")

    def on_mount(self) -> None:
        """Configure the table's look, then build it once the layout is ready.

        Turns on zebra stripes and row-based selection. The build is
        scheduled with ``call_after_refresh`` so the screen has a real width
        by the time the column sizes are calculated.
        """
        table = self.query_one(DataTable)
        table.zebra_stripes = True
        table.cursor_type = "row"
        self.call_after_refresh(self.build_table)
        self.log(self.query_one("#search_type").tree)

    # ---- Table helpers ----
    def move_table_curosr(self, pos: int):
        """Move the table cursor to the row at index ``pos``.

        A negative ``pos`` counts from the end, so ``-1`` is the last row.
        """

        grid = self.query_one(DataTable)
        if pos < 0:
            pos = grid.row_count + pos
        grid.move_cursor(row=pos)

    def build_table(self, results=None) -> None:
        """Redraw the whole table from ``self.book.items``.

        Clears the table, sizes the columns from the current screen width
        using ``const.WEIGHTS`` (the last column absorbs any rounding
        leftover), and adds one numbered row per contact. The cursor is put
        back on the row that was selected before, or on the last row if that
        row no longer exists.
        """
        table = self.query_one(DataTable)
        cursor = table.cursor_coordinate  # remember the selection
        table.clear(columns=True)

        if results is None:
            results = list(enumerate(self.book.items, start=1))

        usable = max(self.size.width - const.OVERHEAD, len(const.LABELS) * 10)
        widths = [int(usable * w) for w in const.WEIGHTS]
        widths.append(usable - sum(widths))  # last column absorbs rounding

        for label, width in zip(const.LABELS, widths):
            table.add_column(label, width=width)

        for n, item in results:
            table.add_row(
                item["fname"].title(),
                item["lname"].title(),
                item["address"].title(),
                item["contactno"],
                label=str(n),
            )

        if table.row_count:
            table.move_cursor(
                row=min(cursor.row, table.row_count - 1),
                column=cursor.column,
            )

    def refresh_views(self) -> None:
        """Sync the table and the index dropdowns with the current contacts.

        Rebuilds the table, then resets the Edit and Delete index selectors
        so they list 1 to N for the current number of contacts. Their
        selection is cleared, and they are disabled when the book is empty.
        """
        self.build_table()
        for id in ("edit_index", "del_index"):
            selector = self.query_one(f"#{id}", Select)
            selector.set_options([(str(i), str(i)) for i in range(1, len(self.book.items) + 1)])
            selector.value = Select.NULL
            selector.disabled = not self.book.items

    # ---- Search helpers ----
    def refresh_table(self) -> None:
        query = self.query_one("#search_input", Input).value
        field = self.query_one("#search_type", Select).value
        self.build_table(self.book.search_contacts(field, query))

    # ---- Event handlers ----
    def on_resize(self, event: events.Resize) -> None:
        """Rebuild the table when the terminal is resized so columns still fit."""

        self.build_table()

    def action_unfocus(self) -> None:
        tables = self.query(DataTable)
        if tables:
            tables.first().focus()
        else:
            self.set_focus(None)

    @on(Select.Changed, "#edit_index, #del_index")
    def fill_inputs(self, event: Select.Changed) -> None:
        """Pre-fill the Edit form with the chosen contact's current details.

        Runs when an index is picked in the Edit panel. Also moves the table
        cursor to that contact. Does nothing if the selection was cleared.

        Delete form also uses this even without input fields
        for the sake of reloading its index list
        """
        if not isinstance(event.value, str):
            return
        chosen = int(event.value) - 1
        person = self.book.items[chosen]
        self.move_table_curosr(chosen)

        self.query_one("#edit_fname", QuietInput).value = person["fname"].title()
        self.query_one("#edit_lname", QuietInput).value = person["lname"].title()
        self.query_one("#edit_address", QuietInput).value = person["address"].title()
        self.query_one("#edit_contactno", QuietInput).value = person["contactno"].title()

    @on(Input.Changed, "#search_input")
    def on_search_input_changed(self, event: Input.Changed) -> None:
        self.refresh_table()

    @on(Select.Changed, "#search_type")
    def on_search_type_changed(self, event: Input.Changed) -> None:
        self.refresh_table()

    # Button Logic
    def on_button_pressed(self, event: Button.Pressed) -> None:
        """Handle every button press on this screen.

        Menu buttons (Add, Edit, Delete, Back) switch panels, after checking
        that the action is possible, for example that the book isn't full or
        empty. Submit buttons validate the input through ``self.book``, apply
        the change, save, refresh the views, and return to the actions panel.
        Invalid input shows an error notification and changes nothing.
        """
        # Menu buttons logic, Add, Edit, Delete, Back
        if event.button.id == "add_user":
            ok, msg = self.book.list_validate()
            if not ok:
                self.notify(msg, title="ERROR", severity="error")
                return
            self.query_one(ContentSwitcher).current = "add_menu"

        if event.button.id == "edit_user":
            if not self.book.items:
                self.notify("No users to edit. Add a user first.")
                return
            self.query_one(ContentSwitcher).current = "edit_menu"

        if event.button.id == "delete_user":
            if not self.book.items:
                self.notify("No users to delete. Add a user first.")
                return
            self.query_one(ContentSwitcher).current = "delete_menu"

        if event.button.id == "sub_back":
            self.query_one(ContentSwitcher).current = "actions"

        if event.button.id == "back":
            self.app.pop_screen()

        # Sub Menu submission Logic

        # Add User submission
        if event.button.id == "add_submit":
            fname = self.query_one("#add_fname", QuietInput).value.lower()
            lname = self.query_one("#add_lname", QuietInput).value.lower()
            address = self.query_one("#add_address", QuietInput).value.lower()
            contactno = self.query_one("#add_contactno", QuietInput).value

            ok, msg = self.book.user_validate(fname, lname, address, contactno)
            if not ok:
                self.notify(msg, title="ERROR", severity="error")
                return

            self.book.add(fname, lname, address, contactno)
            self.book.save()
            self.refresh_views()
            for field_id in ("add_fname", "add_lname", "add_address", "add_contactno"):
                self.query_one(f"#{field_id}", QuietInput).value = ""
            self.query_one(ContentSwitcher).current = "actions"
            self.move_table_curosr(-1)

            self.notify("User Added Succesfully!")
        # Edit User submission
        if event.button.id == "edit_submit":
            index = self.query_one("#edit_index", Select).value
            fname = self.query_one("#edit_fname", QuietInput).value.lower()
            lname = self.query_one("#edit_lname", QuietInput).value.lower()
            address = self.query_one("#edit_address", QuietInput).value.lower()
            contactno = self.query_one("#edit_contactno", QuietInput).value
            if not isinstance(index, str):
                return
            ok, msg = self.book.edit_validate(index, fname, lname, address, contactno)
            if not ok:
                self.notify(msg, title="ERROR", severity="error")
                return

            self.book.edit(int(index) - 1, fname, lname, address, contactno)
            self.book.save()
            self.refresh_views()
            for field_id in (
                "edit_fname",
                "edit_lname",
                "edit_address",
                "edit_contactno",
            ):
                self.query_one(f"#{field_id}", QuietInput).value = ""
            self.query_one(ContentSwitcher).current = "actions"
            self.move_table_curosr(int(index) - 1)
            self.notify("User Edited Succesfully!")

        # Delete User submission
        if event.button.id == "delete_submit":
            index = self.query_one("#del_index", Select).value
            if not isinstance(index, str):
                return
            self.book.delete(index)
            self.book.save()
            self.refresh_views()
            self.query_one(ContentSwitcher).current = "actions"
            self.move_table_curosr(int(index))
            self.notify("User Deleted Succesfully!")
