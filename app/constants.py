import sys
from pathlib import Path

if getattr(sys, "frozen", False):
    # Resources bundled by PyInstaller
    ROOT = Path(sys._MEIPASS)

    # Writable data directory beside the executable
    DATA_DIR = Path(sys.executable).parent / "data"
else:
    ROOT = Path(__file__).parent.parent
    DATA_DIR = ROOT / "data"

DATA_DIR.mkdir(parents=True, exist_ok=True)

DATA_PATH = DATA_DIR / "logbook.json"
ASCII_DIR = ROOT / "assets" / "ascii"

MIN_W = 100
MIN_H = 40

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
