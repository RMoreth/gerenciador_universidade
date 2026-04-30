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

from PySide6.QtWidgets import QWidget
from PySide6.QtGui import QPalette, QColor
from PySide6.QtCore import QTimer
from gui.ui.aluno import Ui_PageAluno
from utils.colors import Colors


class PageAluno(QWidget):
    def __init__(self):
        super().__init__()

        self.ui = Ui_PageAluno()
        self.ui.setupUi(self)
        self.setup_ui()
        self.setup_connections()
        QTimer.singleShot(0, self.apply_placeholder)

    def apply_placeholder(self):
        palette = self.ui.search_input.palette()
        palette.setColor(QPalette.PlaceholderText,
                         QColor(Colors.COLOR_INPUT_PLACEHOLDER))
        self.ui.search_input.setPalette(palette)
        self.ui.combobox_ativo.setPalette(palette)
        self.ui.combobox_curso.setPalette(palette)
        self.ui.combobox_departamento.setPalette(palette)
        print(self.objectName())

        self.ui.search_input.update()

    def setup_ui(self):
        pass

    def setup_connections(self):
        self.ui.search_input.textChanged.connect(self.on_search)

    def on_search(self, text):
        print(text)
