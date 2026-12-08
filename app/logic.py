import json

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
        with open(self.path, "w") as f:
            json.dump(self.items, f, indent=4)

    def add(self, fname, lname, address, contactno):
        self.items.append(
            {"fname": fname, "lname": lname, "address": address, "contactno": contactno}
        )

    def edit(
        self, index: int, fname: str, lname: str, address: str, contactno: str
    ) -> None:
        item = {
            "fname": fname or self.items[index]["fname"],
            "lname": lname or self.items[index]["lname"],
            "address": address or self.items[index]["address"],
            "contactno": contactno or self.items[index]["contactno"],
        }

        # with open("out.txt", "rw") as f:
        #     print(item, file=f)

        self.items[index] = item

    def name_validate(self, string, label, min_length, max_length) -> tuple[bool, str]:
        string = string.strip()
        allowed = " '-"
        if not string:
            return False, f"{label} cannot be empty"
        elif not all(ch.isalpha() or ch in allowed for ch in string) or not any(
            ch.isalpha() for ch in string
        ):
            return False, f"{label} can only contain letters, spaces, ' and -"
        elif not min_length <= len(string) <= max_length:
            return (
                False,
                f"{label} must be between {min_length} and {max_length} characters",
            )
        else:
            return True, ""

    def address_validate(
        self, string: str, label: str, min_length: int, max_length: int
    ) -> tuple[bool, str]:
        string = string.strip()
        allowed = " ,.-#'"
        if not string:
            return False, f"{label} cannot be empty"
        elif not all(ch.isalnum() or ch in allowed for ch in string) or not any(
            ch.isalpha() for ch in string
        ):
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
            return True, ""

    def user_validate(self, fname, lname, address, contactno):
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

    def edit_validate(
        self, index: str, fname: str, lname: str, address: str, contactno: str
    ):
        try:
            index_num = int(index)
        except ValueError:
            return False, f"Index must be a number"

        if 1 > index_num > 100:
            return False, f"Index is out of range (1-100)"
        elif self.items[index_num] is None:
            return False, f"User not found at index {index_num}"
        else:
            return True, ""

    def list_validate(self):
        if len(self.items) >= 100:
            return False, "List is at Maximum Capacity (100 Users)"
        return True, ""
