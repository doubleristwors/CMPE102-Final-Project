import json

MAX_CONTACTS = 100
# Logic for Address Book, (adding, deleting, editing, searching)
class Actions:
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
        if len(self.items) >= MAX_CONTACTS:
            raise Exception("Maximum number of contacts reached.")
        self.items.append(
            {"fname": fname, "lname": lname, "address": address, "contactno": contactno}
        )

