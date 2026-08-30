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

from PySide6.QtCore import Qt, QAbstractTableModel
from datetime import date


class AlunoTableModel(QAbstractTableModel):
    def __init__(self, data=None):
        super().__init__()
        self._data = data or []

        self._columns = [
            ("ID", "id_aluno"),
            ("Nome", "nome"),
            ("Email", "email"),
            ("CPF", "cpf"),
            ("Data de Nascimento", "data_nasc"),
            ("Curso", "curso"),
            ("Status", "status_matricula"),
        ]

    def rowCount(self, parent=None):
        return len(self._data)

    def columnCount(self, parent=None):
        return len(self._columns)

    def data(self, index, role=Qt.DisplayRole):
        if not index.isValid():
            return None

        # TEXT
        if role == Qt.DisplayRole:

            aluno = self._data[index.row()]

            _, campo = self._columns[index.column()]

            value = aluno.get(campo)

            if isinstance(value, date):
                return value.strftime("%d/%m/%Y")
            return value

        if role == Qt.TextAlignmentRole:
            return Qt.AlignCenter
        return None

    def headerData(self, section, orientation, role=Qt.DisplayRole):
        if role == Qt.DisplayRole:

            if orientation == Qt.Horizontal:
                return self._columns[section][0]

        return None

    def att_data(self, new_data):
        self.beginResetModel()
        self._data = new_data
        self.endResetModel()

    def get_all_data(self):
        dados = []

        for row in range(self.rowCount()):
            linha = []

            for column in range(self.columnCount()):
                index = self.index(row, column)
                linha.append(self.data(index))

            dados.append(linha)

        return dados
