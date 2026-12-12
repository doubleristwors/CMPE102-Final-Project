import json
from pathlib import Path

MAX_CONTACTS = 100


# Logic for Address Book, (adding, deleting, editing, searching)
class Actions:
    items: list[dict]

    def __init__(self, path):
        self.path = path
        self.items = []
        self.load()

    def load(self):
        try:
            with open(self.path) as f:
                self.items = json.load(f)
        except (FileNotFoundError, json.JSONDecodeError):
            self.items = []

    def save(self):
        Path(self.path).parent.mkdir(parents=True, exist_ok=True)
        with open(self.path, "w") as f:
            json.dump(self.items, f, indent=4)

    def add(self, fname: str, lname: str, address: str, contactno: str) -> None:
        self.items.append({"fname": fname, "lname": lname, "address": address, "contactno": contactno})

    def edit(self, index: int, fname: str, lname: str, address: str, contactno: str) -> None:
        item = {
            "fname": fname or self.items[index]["fname"],
            "lname": lname or self.items[index]["lname"],
            "address": address or self.items[index]["address"],
            "contactno": contactno or self.items[index]["contactno"],
        }
        self.items[index] = item

    def delete(self, index: str):
        try:
            index_num = int(index) - 1
        except ValueError:
            return False, "Index must be a number"
        self.items.pop(index_num)

    def search_contacts(self, field, query):
        results = []
        query = query.strip().lower()
        for index, person in enumerate(self.items):
            if query in person[field]:
                results.append((index, person))
        return results

    def name_validate(self, string, label, min_length, max_length) -> tuple[bool, str]:
        string = string.strip()
        allowed = " '-"
        if not string:
            return False, f"{label} cannot be empty"
        elif not all(ch.isalpha() or ch in allowed for ch in string) or not any(ch.isalpha() for ch in string):
            return False, f"{label} can only contain letters, spaces, ' and -"
        elif not min_length <= len(string) <= max_length:
            return (
                False,
                f"{label} must be between {min_length} and {max_length} characters",
            )
        else:
            return True, ""

    def address_validate(self, string: str, label: str, min_length: int, max_length: int) -> tuple[bool, str]:
        string = string.strip()
        allowed = " ,.-#'"
        if not string:
            return False, f"{label} cannot be empty"
        elif not all(ch.isalnum() or ch in allowed for ch in string) or not any(ch.isalpha() for ch in string):
            return False, f"{label} can only contain letters, spaces, ' and -"
        elif not min_length <= len(string) <= max_length:
            return (
                False,
                f"{label} must be between {min_length} and {max_length} characters",
            )
        else:
            return True, ""

    def contact_validate(self, num: str, label: str, length: int) -> tuple[bool, str]:
        num = num.replace("-", "").replace(" ", "").strip()

        if not num:
            return False, f"{label} cannot be empty"
        elif not num.isdigit():
            return False, f"{label} can only only be an integer"
        elif not len(num) == length:
            return (
                False,
                f"{label} must be {length} characters",
            )
        else:
            for pos, dig in enumerate(num):
                if pos in [0, 1]:
                    if pos == 0:
                        if int(dig) != 0:
                            return False, f"{label} must start with '09' "
                    if pos == 1:
                        if int(dig) != 9:
                            return False, f"{label} must start with '09' "
            return True, ""

    def user_validate(self, fname: str, lname: str, address: str, contactno: str):
        ok, errormsg = self.name_validate(fname, "First Name", 2, 30)
        if not ok:
            return False, errormsg
        ok, errormsg = self.name_validate(lname, "Last Name", 2, 30)
        if not ok:
            return False, errormsg
        ok, errormsg = self.address_validate(address, "Address", 3, 100)
        if not ok:
            return False, errormsg
        ok, errormsg = self.contact_validate(contactno, "Contact Number", 11)
        if not ok:
            return False, errormsg
        return True, ""

    def edit_validate(self, index: str, fname: str, lname: str, address: str, contactno: str):
        try:
            index_num = int(index)
        except ValueError:
            return False, "Index must be a number"

        if not 1 <= index_num <= len(self.items):
            return False, f"Index is out of range (1-{len(self.items)})"
        return self.user_validate(fname, lname, address, contactno)

    def list_validate(self):
        if len(self.items) >= MAX_CONTACTS:
            return False, "List is at Maximum Capacity (100 Users)"
        return True, ""
