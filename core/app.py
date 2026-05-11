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

import sys

from PySide6.QtWidgets import QApplication

from database.db_manager import DatabaseManager
from database.lookup_dao import LookupDAO
from controllers.controllers import Controllers

from gui.main_window import MainWindow


class App:
    def __init__(self):
        self.app = QApplication(sys.argv)

        self.db = DatabaseManager(
            host="localhost",
            user="root",
            password="Ricardo&Danubia",
            database="sistema_academico"
        )

        self.controller = Controllers(self.db)

        self.window = MainWindow(self.controller)
        self.app.setStyleSheet(
            self.window.load_stylesheet()
        )

    def run(self):

        self.window.show()
        sys.exit(self.app.exec())
