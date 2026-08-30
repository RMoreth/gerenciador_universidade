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

from PySide6.QtCore import Qt, QAbstractTableModel


class TelefonesTableModel(QAbstractTableModel):
    def __init__(self, data=None):
        super().__init__()

        self._data = data or []

    def rowCount(self, parent=None):
        return len(self._data)

    def columnCount(self, parent=None):
        return 2

    def data(self, index, role=Qt.DisplayRole):
        if not index.isValid():
            return None

        telefone = self._data[index.row()]

        if role == Qt.DisplayRole:
            if index.column() == 0:
                return telefone["prioridade"]
            elif index.column() == 1:
                return telefone["numero"]

        elif role == Qt.TextAlignmentRole:
            return Qt.AlignCenter

        return None

    def headerData(self, section, orientation, role=Qt.DisplayRole):
        if role == Qt.DisplayRole:
            if orientation == Qt.Horizontal:
                if section == 0:
                    return "Prioridade"
                elif section == 1:
                    return "Número"
        return None

    def add_telefone(self, data):

        if not data:
            return

        self._data.append(data)

        self.layoutChanged.emit()

    def remove_telefone(self, row):
        if row < 0 or row >= len(self._data):
            return

        del self._data[row]

        self.layoutChanged.emit()

    def get_data(self):
        return self._data

    def att_data(self, new_data):
        self.beginResetModel()
        self._data = new_data
        self.endResetModel()
