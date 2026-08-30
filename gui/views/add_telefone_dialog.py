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
from PySide6.QtWidgets import QAbstractItemView, QDialog, QDialogButtonBox, QFormLayout, QHeaderView, QMessageBox
from PySide6.QtCore import QRegularExpression
from PySide6.QtGui import QRegularExpressionValidator
from gui.ui.ui_add_telefone import Ui_add_telefone_dialog


class AddTelefoneDialog(QDialog):
    def __init__(self, controllers):
        super().__init__()
        self.controllers = controllers
        self.data = None
        self.ui = Ui_add_telefone_dialog()

        self.ui.setupUi(self)
        self.setup_ui()

    def setup_ui(self):
        self.ui.combobox_prioridade.addItems([
            "Emergência",
            "Principal",
            "Secundário",
        ])

        btn_salvar = self.ui.buttonBox.button(
            QDialogButtonBox.Save
        )
        btn_salvar.setText("Adicionar")
        btn_salvar.clicked.connect(
            self.on_save
        )
        regex = QRegularExpression(r"^\d{0,11}$")

        self.phone_validator = QRegularExpressionValidator(regex)
        self.ui.input_numero.setValidator(
            self.phone_validator
        )

    def on_save(self):
        prioridade = self.ui.combobox_prioridade.currentText()
        numero = self.ui.input_numero.text()

        if len(numero) < 9:
            QMessageBox.warning(
                self,
                "Dados inválidos",
                "Verifique o numero do telefone."
            )

            return

        self.data = {
            "id_telefone": None,
            "prioridade": prioridade,
            "numero": numero,
        }
        self.accept()

    def get_data(self):
        return self.data
