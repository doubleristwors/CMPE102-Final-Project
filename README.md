# Address Book

A Python terminal user interface (TUI) for managing a small address book. This
project was created for a CMPE 102 final project and is being developed toward
the original assignment requirements: store up to 100 contacts, validate user
input, and provide contact-management actions.

> **Project status:** The Textual interface, contact listing, add/edit/delete flows,
> field validation for new contacts, and JSON persistence are implemented.
> Search is not yet functional, even though related controls appear
> in the interface. See [Current functionality](#current-functionality) for
> details.

## Contents

- [Requirements](#requirements)
- [Getting started](#getting-started)
- [Using the application](#using-the-application)
- [Current functionality](#current-functionality)
- [Validation rules](#validation-rules)
- [Data storage](#data-storage)
- [Project layout](#project-layout)
- [Development notes](#development-notes)
- [Original assignment](#original-assignment)

## Requirements

- Python 3.9 or later
- A terminal that supports Textual's interactive interface

The application uses [Textual](https://textual.textualize.io/) to render its
terminal interface. The repository's `requirements.txt` pins Textual and its
dependencies.

## Getting started

From the project directory, create and activate a virtual environment, then
install the listed dependencies:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Run the application with:

```powershell
python main.py
```

If PowerShell prevents activation of the virtual environment, run the app using
its interpreter directly:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe main.py
```

The UI is designed for a terminal at least **100 columns wide and 40 rows
high**. A warning is shown when the window is smaller.

## Using the application

1. Start the app with `python main.py`.
2. Select **Open Table** from the welcome screen.
3. Review the contacts in the table. The table displays each contact's first
   name, last name, address, and contact number; row numbers are used to select
   records for editing.
4. Choose **Add User** to enter a contact
5. Choose **Edit User** to select a contact and update its fields.
6. Choose **Delete User** to select a
   contact and delete the contact.
7. Type a search query and select which field to search from (First Name, Last Name, Address, Contact Number).
8. Select **Back** to return to the welcome screen.
9. Select **Quit** or press **q** to close the application.

Successful additions and edits are saved immediately to the JSON data file.
Notifications report validation errors and successful changes.

## Current functionality

| Assignment feature      | Status in the current project                                                                                                                 |
| ----------------------- | --------------------------------------------------------------------------------------------------------------------------------------------- |
| Add a contact           | Implemented. The add form accepts a first name, last name, address, and contact number, validates them, and saves the new record.             |
| Edit a contact          | Implemented. Select a row by its one-based index. Empty edit fields retain the existing value. The selected record is saved after submission. |
| Delete a contact        | Not implemented yet. A **Delete User** button is displayed, but it currently has no delete action.                                            |
| View contacts           | Implemented through the table screen, opened using **Open Table**.                                                                            |
| Search contacts         | Not implemented yet. The search input and field selector are displayed, but entering a query does not filter or search contacts.              |
| Exit                    | Implemented through the welcome screen's **Quit** button or the global **q** key binding.                                                     |
| Maximum of 100 contacts | The add screen is blocked when the contact list has 100 or more records.                                                                      |

### Input validation caveat

New contacts are validated before they are added. For edits, the selected
record index is checked, but the replacement field values are not currently
passed through the add-contact validators. Empty edit values mean “keep the
existing value”; non-empty values are accepted as entered. Contact-number
formatting is also validated after removing spaces and hyphens, while the
entered string itself is what is stored.

These are current implementation details, not guarantees that edited records
always meet the add-contact validation rules.

## Validation rules

The add-contact form applies these rules:

| Field          | Rules                                                                                                                                   |
| -------------- | --------------------------------------------------------------------------------------------------------------------------------------- |
| First name     | Required; 2–30 characters; letters, spaces, apostrophes, and hyphens only; must contain at least one letter.                            |
| Last name      | Required; 2–30 characters; letters, spaces, apostrophes, and hyphens only; must contain at least one letter.                            |
| Address        | Required; 3–100 characters; letters, numbers, spaces, commas, periods, hyphens, `#`, and apostrophes; must contain at least one letter. |
| Contact number | Required; 11 digits. Spaces and hyphens are ignored when checking the digit count.                                                      |

Leading and trailing whitespace is ignored during validation. An invalid
submission displays an error notification and does not add a new contact.

## Data storage

Contact records are stored in [`data/logbook.json`](data/logbook.json) as a JSON
array. Each record has this shape:

```json
{
  "fname": "Jane",
  "lname": "Doe",
  "address": "123 Maple St.",
  "contactno": "09123456789"
}
```

The application loads this file when it starts and writes updates after an
addition or edit. The repository currently includes sample contact data in
this file. If the file is missing or contains invalid JSON, the current loader
starts with an empty contact list; saving creates the parent directory if
needed.

Contact numbers are stored as strings so leading zeroes are preserved.

## Project layout

```text
.
├── main.py                 # Application entry point and top-level Textual app
├── style.tcss              # Textual styles for screens, tables, and controls
├── requirements.txt        # Pinned Python dependencies
├── app/
│   ├── __init__.py
│   ├── constants.py        # Minumum Width & Height, Path to Root, etc.
│   ├── logic.py            # Contact data, persistence, and validation logic
│   └── screens.py          # Welcome screen, contact table, and forms
│
├── assets/
│   └───ascii/              # Title, Labels, Art
│
├── data/
│   └── logbook.json        # Does not exist until app is initialized
└── base_code/              # Earlier assignment/reference implementation files
```

### Main components

- **`main.py`** creates the Textual application and its `Actions` address-book
  instance, then opens the welcome screen.
- **`app/constants.py`** holds all of the constant variables used
  throughout the app, such as ROOT path, DataTable padding
  and margin, etc.
- **`app/logic.py`** loads and saves the JSON list, adds and edits records,
  validates new contact fields, checks edit indexes, and enforces the 100-entry
  capacity before showing the add form.
- **`app/screens.py`** builds the UI: the welcome screen, data table, action
  menu, and add/edit forms. It refreshes the table and edit selector after
  contact changes.
- **`style.tcss`** controls the terminal layout, colors, buttons, table, and
  minimum-window warning.
- **`ascii/`** holds decorative title and action text loaded by the screens.
- **`data/logbook.json`** is the active data file used by the app.
- **`base_code/`** contains earlier/reference code and a validation script; it
  is separate from the current `main.py` application.

## Development notes

- The application has no separate database service; its data store is the
  local JSON file.
- The runtime data file is relative to the project location, so run the app
  from the project directory to keep its files and styles available.
- The included `base_code/test_validation.py` refers to an older
  `temp_project` module and legacy function names. It is not a test suite for
  the current Textual application.
- Search and deletion, validation of edited field values, and tests for the
  current app are remaining areas to complete against the original assignment.

## Original assignment

The project brief asks for an address book that can contain 100 entries, with
data and response validation, and the following actions:

1. Add a contact using first name, last name, address, and contact number.
2. Edit a contact selected by its entry number.
3. Delete a contact selected by its entry number, shifting later entries
   forward after deletion.
4. View all contacts.
5. Search by first name, last name, address, or contact number, showing all
   matches or reporting that no match exists.
6. Exit the program.

The feature table above describes which parts of that brief are currently
implemented in the project.
