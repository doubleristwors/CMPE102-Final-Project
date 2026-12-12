# TermiNotes

<p align="center">
    <img width="487" height="487" alt="TermiNote" src="https://github.com/user-attachments/assets/2137f73d-2eae-458a-9a33-1df8a8cd5f68" />
</p>
A Python terminal user interface (TUI) for managing a small address book. This
project was created for a CMPE 102 final project and follows the original
assignment requirements: store up to 100 contacts, validate user input, and
provide contact-management actions.

## Contents
- [Download](#download)
- [Requirements](#requirements)
- [Building from Source](#building-from-source)
- [Getting started](#getting-started)
- [Using the application](#using-the-application)
- [Current functionality](#current-functionality)
- [Validation rules](#validation-rules)
- [Data storage](#data-storage)
- [Project layout](#project-layout)
- [Development notes](#development-notes)
- [Original assignment](#original-assignment)

## Download

Want to use the application without setting up a Python environment?

Download the latest prebuilt Windows executable from the [Releases](https://github.com/doubleristwors/CMPE102-Final-Project/releases) page.

### Installation

1. Download `TermiNotes-Windows-x64.zip` from the latest release.
2. Extract the ZIP archive.
3. Open the extracted `TermiNotes` folder.
4. Run `TermiNotes.exe`.

**Requirements:**
- Windows 10/11 (64-bit).
- A terminal that supports Textual's interactive interface.

Python does not need to be installed when using the prebuilt executable.

The application runs in a terminal window, which is required for its TUI.

## Requirements

- Python 3.14 or later (developed and tested on 3.14.7)
- A terminal that supports Textual's interactive interface

The application uses [Textual](https://textual.textualize.io/) to render its
terminal interface. The repository's `requirements.txt` pins Textual and its
dependencies.

## Building from Source

Prefer to run or modify the application yourself? You can clone the repository and build your own executable.

### Requirements

- Python 3.14 or later.
- Git.
- A terminal that supports Textual.

### 1. Clone the repository

```powershell
git clone https://github.com/doubleristwors/CMPE102-Final-Project.git
cd CMPE102-Final-Project
```

### 2. Create a virtual environment

```powershell
py -m venv .venv
```

Activate it:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```powershell
python -m pip install -r requirements.txt
```

### 4. Run the application

```powershell
python main.py
```

### 5. Build the Windows executable (Optional)

To package the application into a standalone Windows executable, install PyInstaller:

```powershell
python -m pip install pyinstaller
```

Run the provided build script:

```powershell
.\build.bat
```

Once the build completes, the packaged application will be available in:

```text
dist/
└── TermiNotes/
    ├── TermiNotes.exe
    └── _internal/
```

Run `AddressBook.exe` to launch the packaged application.

**Note:** The `dist/` directory contains the finished application, while `build/` contains intermediate PyInstaller files. Neither directory needs to be committed to the repository.
## Using the application

1. Start the app with `python main.py`.
2. Select **Open Table** from the welcome screen.
3. Review the contacts in the table. Each row shows the contact's first name,
   last name, address, and contact number. The number to the left of each row is
   its **entry number**, which is what the Edit and Delete screens use.
4. To **search**, type in the search box and choose a field (First Name, Last
   Name, Address, or Contact No.) from the dropdown beside it. The table filters
   as you type, matching any part of the field regardless of upper or lower
   case. Clear the box to show every contact again. Rows keep their original
   entry numbers while filtered.
5. Choose **Add User**, fill in the four fields, and select **Submit**.
6. Choose **Edit User**, pick an entry number from the **Index** dropdown (the
   form fills in that contact's current details), change what you need, and
   select **Submit**.
7. Choose **Delete User**, pick an entry number from the **Index** dropdown, and
   select **Submit**. All later entries move forward by one.
8. Select **Back** to return to the previous screen.
9. Select **Quit** or press **q** to close the application.

**Navigation tips:** the arrow keys and **Tab** move between widgets, and **Esc**
moves focus back to the table. Pressing **Enter** inside a form field does not
submit the form; use the **Submit** button.

Additions, edits, and deletions are saved immediately to the JSON data file.
Notifications report validation errors and successful changes.

## Current functionality

| Assignment feature      | Status in the current project                                                                                                                                                                                                  |
| ----------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Add a contact           | Implemented. The add form accepts a first name, last name, address, and contact number, validates them, and saves the new record.                                                                                              |
| Edit a contact          | Implemented. The entry number is chosen from a dropdown (so an invalid number can't be entered), the form is pre-filled, and all four fields are validated with the same rules as Add before saving.                           |
| Delete a contact        | Implemented. The entry number is chosen from a dropdown. The record is removed, later entries move forward, and the change is saved. There is no confirmation prompt.                                                          |
| View contacts           | Implemented through the table screen, opened using **Open Table**.                                                                                                                                                             |
| Search contacts         | Implemented. Search by first name, last name, address, or contact number; the table filters live as you type. |
| Exit                    | Implemented through the welcome screen's **Quit** button or the global **q** key binding.                                                                                                                                      |
| Maximum of 100 contacts | The **Add User** button is blocked, with an error notification, once the contact list has 100 records.                                                                                                                         |

### Behavior notes

- Names and addresses are converted to lowercase when stored and shown in Title
  Case in the table. This is what makes search case-insensitive.
- After an add, edit, or delete, the table redraws with **all** contacts even if
  text is still in the search box. Retype in the box or change the search field
  to apply the filter again.
- Contact numbers are validated after removing spaces and hyphens, but the
  number is stored exactly as typed. A number saved as `0912 345 6789` must be
  searched with the same spacing to match.
- Values are stored as typed apart from the lowercase conversion, so leading or
  trailing spaces are kept even though validation ignores them.
- Duplicate contacts are allowed.

## Validation rules

The add and edit forms apply the same rules:

| Field          | Rules                                                                                                                                   |
| -------------- | --------------------------------------------------------------------------------------------------------------------------------------- |
| First name     | Required; 2–30 characters; letters, spaces, apostrophes, and hyphens only; must contain at least one letter.                            |
| Last name      | Required; 2–30 characters; letters, spaces, apostrophes, and hyphens only; must contain at least one letter.                            |
| Address        | Required; 3–100 characters; letters, numbers, spaces, commas, periods, hyphens, `#`, and apostrophes; must contain at least one letter. |
| Contact number | Required; 11 digits. Spaces and hyphens are ignored when checking the digit count.                                                      |

Leading and trailing whitespace is ignored during validation. An invalid
submission displays an error notification and does not change any contact.
Because every field is validated on edit, an edit field cannot be left empty.

Entry numbers for Edit and Delete are picked from dropdowns that only list the
numbers that exist, so out-of-range or non-numeric entry numbers can't be
submitted. `logic.py` also re-checks the index as a second safeguard.

## Data storage

Contact records are stored in `data/logbook.json` as a JSON array. Each record
has this shape:

```json
{
  "fname": "jane",
  "lname": "doe",
  "address": "123 maple st.",
  "contactno": "09123456789"
}
```

The application loads this file when it starts and writes updates after every
add, edit, or delete. The file is created on the first save (the `data/` folder
is created if needed). If the file is missing or contains invalid JSON, the
loader starts with an empty contact list.

Contact numbers are stored as strings so leading zeroes are preserved.

## Project layout

```text
CMPE102-Final-Project/
├── app/
│   ├── __init__.py
│   ├── constants.py
│   ├── logic.py
│   └── screens.py
│
├── assets/
│   └── ascii/
│
├── data/
│   └── logbook.json
│
├── main.py
├── style.tcss
├── requirements.txt
├── TermiNotes.spec
├── build.bat
├── README.md
└── .gitignore
```

### Main components

- **`main.py`** creates the Textual application and its `Actions` address-book
  instance, then opens the welcome screen.
- **`app/constants.py`** holds the constant values used throughout the app: the
  root and data paths, the minimum terminal size, DataTable padding and column
  weights, the table labels, and the search field options.
- **`app/logic.py`** (the `Actions` class) loads and saves the JSON list; adds,
  edits, and deletes records; searches by field; validates names, addresses, and
  contact numbers for both add and edit; checks edit indexes; and enforces the
  100-entry capacity before showing the add form.
- **`app/screens.py`** builds the UI: the welcome screen (`MenuScreen`), and the
  table screen (`TableScreen`) with its actions panel (search bar and buttons)
  and add, edit, and delete forms. It refreshes the table and the index
  dropdowns after every change and filters the table as the search box changes.
- **`style.tcss`** controls the terminal layout, colors, buttons, table, and
  minimum-window warning.
- **`assets/ascii/`** holds decorative title and action text loaded by the
  screens.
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

### Remaining work

- Show a "no matching entry" notification when a search returns no results.
- Strip leading and trailing whitespace before saving contacts.
- Correct the address error message, which lists only letters, spaces,
  apostrophes, and hyphens even though digits, commas, periods, and `#` are
  also allowed.
- Re-apply the active search filter after an add, edit, or delete.
- Use the `MAX_CONTACTS` constant in `logic.py` in `list_validate()` instead of
  the hard-coded `100`.
- Add tests for the current Textual app.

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

The feature table above describes how each part of that brief is implemented in
the project.
