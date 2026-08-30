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
from PySide6.QtCore import QDate


class Normalizer:
    @staticmethod
    def to_digit(value: str) -> str:
        return "".join(c for c in value if c.isdigit())

    @staticmethod
    def data(value: QDate) -> str:
        return value.toString("yyyy-MM-dd")

    @staticmethod
    def prioridade(value: str) -> int:
        prioridades = {
            "Emergência": 1,
            "Principal": 2,
            "Secundário": 3
        }

        for telefone in value:
            telefone['prioridade'] = prioridades[telefone['prioridade']]

        return value
