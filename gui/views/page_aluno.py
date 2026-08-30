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

from PySide6.QtWidgets import QDialog, QMenu, QSizePolicy, QWidget, QAbstractItemView, QHeaderView, QMessageBox
from PySide6.QtGui import QPalette, QColor
from PySide6.QtCore import QTimer, Qt

from gui.models.multi_column_filter_proxy import MultiColumnFilterProxy
from gui.views.add_aluno_dialog import ADDAlunoDialog
from gui.views.edit_aluno_dialog import EditAlunoDialog
from gui.ui.aluno import Ui_PageAluno
from utils.colors import Colors


class PageAluno(QWidget):
    def __init__(self, controller):
        super().__init__()

        self.controller = controller
        self.aluno_controller = controller.aluno
        self.lookup = controller.lookup

        self.ui = Ui_PageAluno()

        self.ui.setupUi(self)
        self.setup_ui()
        self.load_curso_combobox()
        self.setup_table()
        self.setup_connections()

        QTimer.singleShot(0, self.apply_placeholder)

    def apply_placeholder(self):
        palette = self.ui.search_input.palette()
        palette.setColor(QPalette.PlaceholderText,
                         QColor(Colors.COLOR_INPUT_PLACEHOLDER))
        self.ui.search_input.setPalette(palette)

        self.ui.search_input.update()

    def setup_table(self):

        # set model and proxy model
        self.model = self.aluno_controller.alunos_model_load()

        self.proxy_model = MultiColumnFilterProxy(columns=[0, 1])
        self.proxy_model.setSourceModel(self.model)
        self.proxy_model.setFilterCaseSensitivity(Qt.CaseInsensitive)
        self.proxy_model.setFilterKeyColumn(-1)

        self.ui.tableview_alunos.setModel(self.proxy_model)

        # set tableview properties

        self.ui.tableview_alunos.setSelectionBehavior(
            QAbstractItemView.SelectRows
        )

        self.ui.tableview_alunos.setSelectionMode(
            QAbstractItemView.SingleSelection
        )
        self.ui.tableview_alunos.setEditTriggers(
            QAbstractItemView.NoEditTriggers
        )

        self.ui.tableview_alunos.setAlternatingRowColors(True)
        self.ui.tableview_alunos.verticalHeader().setVisible(False)

        header = self.ui.tableview_alunos.horizontalHeader()

        header.setSectionResizeMode(0, QHeaderView.Fixed)
        self.ui.tableview_alunos.setColumnWidth(0, 60)

        header.setSectionResizeMode(1, QHeaderView.Stretch)

        header.setSectionResizeMode(2, QHeaderView.Stretch)

        header.setSectionResizeMode(3, QHeaderView.Fixed)
        self.ui.tableview_alunos.setColumnWidth(3, 120)

        header.setSectionResizeMode(4, QHeaderView.Fixed)
        self.ui.tableview_alunos.setColumnWidth(4, 120)

        header.setSectionResizeMode(5, QHeaderView.Stretch)

        self.ui.tableview_alunos.horizontalHeader().setStretchLastSection(True)

        # CONTEXT MENU

        self.ui.tableview_alunos.setContextMenuPolicy(
            Qt.CustomContextMenu
        )
        self.ui.tableview_alunos.customContextMenuRequested.connect(
            self.open_context_menu
        )

        # TOOLTIP

        self.ui.tableview_alunos.setToolTip(
            "Clique com o botão direito para opções de aluno"
        )

    def setup_ui(self):
        self.ui.verticalLayout.setContentsMargins(0, 0, 0, 0)
        self.ui.verticalLayout.setSpacing(10)

        # BTN_ADD_ALUNO
        self.ui.btn_add_aluno.setMinimumHeight(40)
        self.ui.btn_add_aluno.setMaximumHeight(40)

        self.ui.btn_add_aluno.setMaximumWidth(220)
        self.ui.btn_add_aluno.setMinimumWidth(160)

        self.ui.btn_add_aluno.setText("CADASTRAR ALUNO")
        self.ui.btn_add_aluno.clicked.connect(self.open_add_dialog)

        # CONFIG COMBOBOX SIZES AND PLACEHOLDER
        self.ui.combobox_curso, self.setSizePolicy(
            QSizePolicy.Expanding, QSizePolicy. Fixed)
        self.ui.combobox_ativo, self.setSizePolicy(
            QSizePolicy.Expanding, QSizePolicy. Fixed)

        # INSERT COMBOBOX ITENS

        self.ui.combobox_ativo.addItems(["Todos os Status",
                                        "ativa",
                                         "inativa",
                                         "trancado",
                                         ])

        self.ui.search_input.setMinimumWidth(400)

    def load_curso_combobox(self):

        cursos = self.lookup.get_curso_id_names()

        self.ui.combobox_curso.addItem("Todos os Cursos", None)

        for curso in cursos:
            self.ui.combobox_curso.addItem(curso['nome'], curso["id_curso"])

    def open_context_menu(self, position):
        index = self.ui.tableview_alunos.indexAt(position)

        if not index.isValid():
            return

        menu = QMenu()
        editar = menu.addAction("Editar")
        excluir = menu.addAction("Excluir")

        action = menu.exec(
            self.ui.tableview_alunos.mapToGlobal(position)
        )

        if action == editar:
            id_aluno = index.siblingAtColumn(0).data()
            print(f"editar id_aluno {id_aluno}")
            self.open_edit_dialog(id_aluno)
        elif action == excluir:
            id_aluno = index.siblingAtColumn(0).data()

            resposta = QMessageBox.question(
                self.ui.tableview_alunos,
                "Excluir aluno",
                "Tem certeza que deseja excluir este aluno?\n"
                "Essa operação não poderá ser desfeita",
                QMessageBox.StandardButton.Yes
                | QMessageBox.StandardButton.No,
                QMessageBox.StandardButton.No
            )
            if resposta == QMessageBox.StandardButton.Yes:

                resultado = self.aluno_controller.delete_aluno(id_aluno)
                print(resultado)

    def setup_connections(self):
        self.ui.search_input.textChanged.connect(self.on_search)
        self.ui.combobox_curso.currentTextChanged.connect(
            self.on_curso_changed
        )
        self.ui.combobox_ativo.currentTextChanged.connect(
            self.on_status_changed
        )

    def on_search(self, text):
        self.proxy_model.set_search_text(text)

    def on_curso_changed(self, text):
        self.proxy_model.set_curso_filter(text)

    def on_status_changed(self, text):
        self.proxy_model.set_status_filter(text)

    def open_add_dialog(self):
        dialog = ADDAlunoDialog(self.controller)
        resultado = dialog.exec()
        if resultado == QDialog.Accepted:
            id_aluno = dialog.id_aluno

            self.model = self.aluno_controller.alunos_model_load()

            self.ui.search_input.setText(str(id_aluno))
            self.on_search()

    def open_edit_dialog(self, id_aluno):
        dialog = EditAlunoDialog(self.controller, id_aluno)
        resultado = dialog.exec()
        if resultado == QDialog.Accepted:
            self.model = self.aluno_controller.alunos_model_load()
            self.ui.search_input.setText(str(id_aluno))
