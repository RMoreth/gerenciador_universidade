# ///////////////////////////////////////////////////////////////
#
# BY: RICARDO A. MORETH
# PROJECT MADE WITH: Qt Designer and PySide6
# V: 1.0.0
#
# This project can be used freely for all uses, as long as they maintain the
# respective credits only in the Python scripts, any information in the visual
# interface (GUI) can be modified without any implication.
#
# There are limitations on Qt licenses if you want to use your products
# commercially, I recommend reading them on the official website:
# https://doc.qt.io/qtforpython/licenses.html
#
# ///////////////////////////////////////////////////////////////

# IMPORTS

from pathlib import Path

# BASE
BASE_DIR = Path(__file__).resolve().parent.parent

# GUI
GUI_DIR = BASE_DIR / "gui"

# RESOURCES

RESOURCES_DIR = GUI_DIR / "resources"
ICONS_DIR = RESOURCES_DIR / "icons"

# UTILS

UTILS_DIR = BASE_DIR / "utils"

# ICON DOWN ARROW

ICON_DOWN = ICONS_DIR / "down-arrow.png"


print(f"gui---{GUI_DIR}")
print(f"resources---{RESOURCES_DIR}")
print(f"icons---{ICONS_DIR}")
print(f"utils---{UTILS_DIR}")
