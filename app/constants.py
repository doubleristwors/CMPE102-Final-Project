from pathlib import Path

ROOT = Path(__file__).parent.parent
DATA_PATH = ROOT / "data" / "logbook.json"
ASCII_DIR = ROOT / "assets" / "ascii"
MIN_W = 100
MIN_H = 40


# Constants for DataTable
MARGIN = 4 * 2
PADDING = 3 * 2
BORDER = 2
LABEL_COL = 4
CELL_PAD = 2 * 4
SPARE = 2
OVERHEAD = MARGIN + PADDING + BORDER + LABEL_COL + CELL_PAD + SPARE
LABELS = ("First Name", "Last Name", "Address", "Contact No.")
WEIGHTS = (0.2, 0.2, 0.4)
SEARCH_OPTIONS = [
    ("First Name", "fname"),
    ("Last Name", "lname"),
    ("Address", "address"),
    ("Contact No.", "contactno"),
]
