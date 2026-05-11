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

from PySide6.QtWidgets import QMainWindow

from gui.main_window_ui import MainWindowUI

from PySide6.QtCore import (
    QPropertyAnimation,
    QEasingCurve,
)

from utils.paths import UTILS_DIR, ICON_DOWN
from utils.colors import Colors


class MainWindow(QMainWindow):
    def __init__(self, controller):
        super().__init__()

        self.ui = MainWindowUI()

        self.ui.setup_ui(
            self,
            controller,
        )

        self.ui.toggle_btn.clicked.connect(self.toggle_menu)

    def load_stylesheet(self):

        with open(UTILS_DIR / 'style.qss', "r", encoding="utf-8") as f:
            style = f.read()

        return style.format(
            ICON_DOWN=str(ICON_DOWN).replace("\\", "/"),
            **Colors.get_colors_dict()
        )

    def toggle_menu(self):
        menu_width = self.ui.left_menu.width()

        width = 140 if menu_width == 50 else 50

        self.animation = QPropertyAnimation(
            self.ui.left_menu,
            b"minimumWidth"
        )

        self.animation.setStartValue(menu_width)
        self.animation.setEndValue(width)

        self.animation.setDuration(500)

        self.animation.setEasingCurve(
            QEasingCurve.InOutCirc
        )
        self.animation.start()
