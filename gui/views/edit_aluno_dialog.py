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
from PySide6.QtWidgets import QAbstractItemView, QDialog, QHeaderView, QMessageBox, QSizePolicy
from gui.views.add_telefone_dialog import AddTelefoneDialog
from PySide6.QtGui import QFont, QIntValidator

from PySide6.QtCore import QDate, Qt


from gui.ui.ui_edit_aluno import Ui_edit_aluno_dialog
from utils.validator import Validator


class EditAlunoDialog(QDialog):
    def __init__(self, controllers, id_aluno):
        super().__init__()
        self.controllers = controllers
        self.lookup = controllers.lookup
        self.id_aluno = id_aluno
        self.ui = Ui_edit_aluno_dialog()

        self.estados_br = {
            "AC": "Acre",
            "AL": "Alagoas",
            "AP": "Amapá",
            "AM": "Amazonas",
            "BA": "Bahia",
            "CE": "Ceará",
            "DF": "Distrito Federal",
            "ES": "Espírito Santo",
            "GO": "Goiás",
            "MA": "Maranhão",
            "MT": "Mato Grosso",
            "MS": "Mato Grosso do Sul",
            "MG": "Minas Gerais",
            "PA": "Pará",
            "PB": "Paraíba",
            "PR": "Paraná",
            "PE": "Pernambuco",
            "PI": "Piauí",
            "RJ": "Rio de Janeiro",
            "RN": "Rio Grande do Norte",
            "RS": "Rio Grande do Sul",
            "RO": "Rondônia",
            "RR": "Roraima",
            "SC": "Santa Catarina",
            "SP": "São Paulo",
            "SE": "Sergipe",
            "TO": "Tocantins"
        }

        self.ui.setupUi(self)
        self.setup_ui()
        self.setup_telefones_table()
        self.load_curso_combobox()
        self.configurar_validacoes()
        self.load_data_aluno(id_aluno)
        print(id_aluno)

    def setup_telefones_table(self):
        self.model = self.controllers.telefone.telefones_model_load(
            self.id_aluno)

        self.ui.table_telefones.setModel(self.model)

        self.ui.table_telefones.setMaximumWidth(300)
        self.ui.frame_telefone.layout().setAlignment(
            self.ui.table_telefones, Qt.AlignCenter
        )

        header = self.ui.table_telefones.horizontalHeader()
        self.ui.table_telefones.setSelectionBehavior(
            QAbstractItemView.SelectRows
        )
        self.ui.table_telefones.setSelectionMode(
            QAbstractItemView.SingleSelection
        )
        self.ui.table_telefones.setAlternatingRowColors(True)

        header.setSectionResizeMode(0, QHeaderView.Fixed)
        self.ui.table_telefones.setColumnWidth(0, 80)

        header.setSectionResizeMode(1, QHeaderView.Stretch)

        self.selectionmodel_excluir_telefone = (
            self.ui.table_telefones.selectionModel()
        )
        self.selectionmodel_excluir_telefone.selectionChanged.connect(
            self.on_table_selection_changed
        )

    def setup_ui(self):
        # config main layout
        self.ui.verticalLayout.setSpacing(14)
        self.ui.verticalLayout.setContentsMargins(140, 14, 140, 14)
        self.ui.verticalLayout.setSpacing(14)
        self.ui.lb_cadastrar_aluno.setAlignment(Qt.AlignCenter)

        # config combobox cursos

        # config frame dados pessoais
        self.ui.frame_dados_pessoais.setContentsMargins(14, 14, 14, 14)

        # label nome
        self.ui.lb_nome.setMinimumWidth(100)
        self.ui.lb_nome.setMaximumWidth(100)
        self.ui.lb_nome.setAlignment(Qt.AlignRight | Qt.AlignVCenter)
        # input nome
        self.ui.input_nome.setMaximumWidth(490)

        # label data
        # input data
        self.ui.input_data.setCalendarPopup(True)
        self.ui.input_data.setDisplayFormat("dd/MM/yyyy")
        self.ui.input_data.setMaximumDate(QDate.currentDate())

        # config layout cpf email
        self.ui.HLayout_cpf_email.setAlignment(Qt.AlignLeft)
        self.ui.HLayout_cpf_email.setSpacing(10)
        self.ui.HLayout_cpf_email.setStretch(0, 0)
        self.ui.HLayout_cpf_email.setStretch(1, 1)

        # label cpf
        self.ui.lb_cpf.setMinimumWidth(100)
        self.ui.lb_cpf.setMaximumWidth(100)
        self.ui.lb_cpf.setAlignment(Qt.AlignRight | Qt.AlignVCenter)
        # input cpf
        self.ui.input_cpf.setInputMask("000.000.000-00;_")
        self.ui.input_cpf.setFixedWidth(100)
        self.ui.input_cpf.setAlignment(Qt.AlignCenter)

        # label email
        self.ui.lb_email.setFixedWidth(80)
        self.ui.lb_email.setAlignment(Qt.AlignRight | Qt.AlignCenter)
        # input email

        # config frame endereco
        self.ui.frame_endereco.setContentsMargins(14, 14, 14, 14)

        # label cep
        self.ui.lb_cep.setAlignment(Qt.AlignRight | Qt.AlignVCenter)
        # input cep
        self.ui.input_cep.setFixedWidth(80)
        self.ui.input_cep.setInputMask("00000-000;_")
        self.ui.input_cep.setAlignment(Qt.AlignCenter)
        # label estado
        self.ui.lb_estado.setFixedWidth(80)
        self.ui.lb_estado.setAlignment(Qt.AlignRight | Qt.AlignVCenter)
        # input estado
        self.ui.input_estado.addItems(
            self.estados_br.keys()
        )
        self.ui.input_estado.setFixedWidth(60)

        self.ui.input_estado.setSizePolicy(
            QSizePolicy.Fixed,
            QSizePolicy.Fixed
        )

        # label cidade
        self.ui.lb_cidade.setAlignment(Qt.AlignRight | Qt.AlignVCenter)
        # input cidade
        self.ui.input_cidade.setSizePolicy(
            QSizePolicy.Expanding,
            QSizePolicy.Fixed
        )

        self.ui.lb_bairro.setAlignment(Qt.AlignRight | Qt.AlignVCenter)

        self.ui.lb_logradouro.setFixedWidth(80)
        self.ui.lb_logradouro.setAlignment(Qt.AlignRight | Qt.AlignVCenter)

        self.ui.lb_numero.setFixedWidth(80)
        self.ui.lb_numero.setAlignment(Qt.AlignRight | Qt.AlignVCenter)

        self.ui.input_numero.setFixedWidth(50)
        self.int_validator = QIntValidator(0, 99999)
        self.ui.input_numero.setValidator(
            self.int_validator
        )

        self.ui.table_telefones.setAlternatingRowColors(True)
        self.ui.table_telefones.verticalHeader().setVisible(False)

        self.ui.frame_telefone.setContentsMargins(14, 14, 14, 14)
        self.ui.lb_telefones.setText("Telefones")

        self.ui.HLayout_btn_telefone.setSpacing(10)
        self.ui.HLayout_btn_telefone.setAlignment(Qt.AlignCenter)

        self.ui.btn_adicionar_telefone.clicked.connect(
            self.open_add_telefone_dialog)
        self.ui.btn_excluir_telefone.clicked.connect(
            self.on_excluir_selecionado
        )
        self.ui.btn_excluir_telefone.setEnabled(False)

        self.ui.btn_salvar.setMinimumHeight(40)
        self.ui.btn_salvar.clicked.connect(
            self.on_salvar
        )
        self.ui.btn_cancelar.setMinimumHeight(40)
        self.ui.btn_cancelar.clicked.connect(self.on_cancelar)

    def load_curso_combobox(self):

        cursos = self.lookup.get_curso_id_names()
        cursos_font = QFont()
        cursos_font.setPointSize(18)
        cursos_font.setBold(True)

        self.ui.input_curso.addItem("Escolha um curso", None)

        for curso in cursos:
            self.ui.input_curso.addItem(curso['nome'], curso["id_curso"])

        for i in range(self.ui.input_curso.count()):
            self.ui.input_curso.setItemData(
                i, Qt.AlignCenter, Qt.TextAlignmentRole)
            self.ui.input_curso.setItemData(
                i, cursos_font, Qt.FontRole
            )

    def open_add_telefone_dialog(self):
        telefone_dialog = AddTelefoneDialog(self.controllers)
        if telefone_dialog.exec():
            data = telefone_dialog.get_data()

            self.model.add_telefone(data)

    def on_excluir_selecionado(self):
        index = self.ui.table_telefones.currentIndex()
        row = index.row()
        self.model.remove_telefone(row)
        self.ui.table_telefones.clearSelection()

    def on_salvar(self):

        campos_invalidos = self.validar_formulario()

        if campos_invalidos:
            mensagem = "corrija os seguintes campos:\n\n"

            mensagem += "\n".join(
                f"• {campo}" for campo in campos_invalidos
            )

            QMessageBox.warning(
                self,
                "Dados invalidos",
                mensagem
            )

            return
        novos, removidos = self.check_telefones()

        aluno = self.get_aluno_inputs()
        aluno['id_aluno'] = self.data_aluno['id_aluno']
        aluno['id_endereco'] = self.data_aluno['id_endereco']
        print(aluno)

        resultado = self.controllers.aluno.att_aluno(aluno, novos, removidos)
        if resultado:
            QMessageBox.information(
                self,
                "Dados Atualizados",
                f"Dados do aluno atualizados com sucesso!\nID: {aluno['id_aluno']}"
            )
            self.id_aluno = aluno['id_aluno']
            self.accept()
        else:
            QMessageBox.warning(
                self,
                "Erro",
                "Erro na atualização do aluno, tente novamente."
            )
            return

    def configurar_validacoes(self):
        self.validacoes = [
            (self.ui.input_nome, Validator.nome, "Nome"),
            (self.ui.input_cpf, Validator.cpf, "CPF"),
            (self.ui.input_email, Validator.email, "E-mail"),
            (self.ui.input_cep, Validator.cep, "CEP"),
            (self.ui.input_cidade, Validator.nome, "Cidade"),
            (self.ui.input_bairro, Validator.nome, "Bairro"),
            (self.ui.input_numero, Validator.apenas_numeros, "Número"),
        ]
        for widget, validator, _ in self.validacoes:
            self.configurar_validacao(widget, validator)

    def configurar_validacao(self, widget, validator):
        widget.textEdited.connect(
            lambda texto: self.validar_campo(
                widget,
                texto,
                validator
            )
        )

    def validar_campo(self, widget, texto, validator):
        valido = validator(texto)

        widget.setProperty("validation", "valid" if valido else "invalid")
        widget.style().unpolish(widget)
        widget.style().polish(widget)

        print(widget.property("validation"))
        print(valido)

    def validar_formulario(self):
        campos_invalidos = []

        for widget, validator, nome in self.validacoes:
            texto = widget.text()

            valido = validator(texto)

            widget.setProperty(
                "validation",
                "valid" if valido else "invalid"
            )

            widget.style().unpolish(widget)
            widget.style().polish(widget)

            if not valido:
                campos_invalidos.append(nome)

        # Validar curso

        curso_valido = self.ui.input_curso.currentIndex() != 0

        if not curso_valido:
            campos_invalidos.append("Curso")

            self.ui.input_curso.setProperty(
                "validation",
                "invalid"
            )
        else:
            self.ui.input_curso.setProperty(
                "validation",
                "valid"
            )
        self.ui.input_curso.style().unpolish(
            self.ui.input_curso
        )
        self.ui.input_curso.style().polish(
            self.ui.input_curso
        )
        return campos_invalidos

    def on_cancelar(self):

        msg = QMessageBox(self)
        msg.setIcon(QMessageBox.Warning)
        msg.setWindowTitle("CANCELAR CADASTRO")
        msg.setText("Deseja realmente cancelar o cadastro?")
        msg.setInformativeText(
            "Todos os dados preenchidos serão perdidos."
        )
        msg.setStandardButtons(
            QMessageBox.Yes | QMessageBox.No
        )

        msg.setDefaultButton(QMessageBox.No)

        resposta = msg.exec()

        if resposta == QMessageBox.Yes:
            self.close()

    def on_table_selection_changed(self):
        has_selection = (
            self.ui.table_telefones.selectionModel().hasSelection()
        )

        self.ui.btn_excluir_telefone.setEnabled(has_selection)

    def load_data_aluno(self, id_aluno):
        self.data_aluno, self.data_endereco, self.data_telefone_aluno = self.controllers.aluno.get_aluno(
            id_aluno)

        index = self.ui.input_curso.findData(
            self.data_aluno['id_curso']
        )

        if index >= 0:
            self.ui.input_curso.setCurrentIndex(index)

        self.ui.input_nome.setText(self.data_aluno['nome'])
        self.ui.input_cpf.setText(self.data_aluno['cpf'])
        self.ui.input_email.setText(self.data_aluno['email'])
        self.ui.input_data.setDate(self.data_aluno['data_nasc'])

        self.ui.input_cep.setText(self.data_endereco['cep'])
        self.ui.input_estado.findText(self.data_endereco['estado'])
        self.ui.input_cidade.setText(self.data_endereco['cidade'])
        self.ui.input_bairro.setText(self.data_endereco['bairro'])
        self.ui.input_logradouro.setText(self.data_endereco['logradouro'])
        self.ui.input_numero.setText(str(self.data_endereco['numero']))

        prioridades = {
            1: "Emergência",
            2: "Principal",
            3: "Secundário"
        }

        for telefone in self.data_telefone_aluno:
            telefone["prioridade"] = prioridades.get(
                telefone["prioridade"],
                "Desconhecida"
            )
            self.model.add_telefone(telefone)
        self.telefones_originais = self.model.get_data().copy()

        print(f"data_aluno: {self.data_aluno}")
        print(f"data_endereco: {self.data_endereco}")
        print(f"data_telefone_aluno: {self.data_telefone_aluno}")

    def check_telefones(self):
        telefones_atualizado = self.model.get_data()

        ids_originais = {
            telefone['id_telefone']
            for telefone in self.telefones_originais
        }
        ids_atuais = {
            telefone['id_telefone']
            for telefone in telefones_atualizado
            if telefone['id_telefone'] is not None
        }

        removidos = ids_originais - ids_atuais

        novos = [
            telefone
            for telefone in telefones_atualizado
            if telefone['id_telefone'] is None
        ]

        print(f"originais: {ids_originais}")
        print(f"atuais: {ids_atuais}")
        print(f"removidos: {removidos}")
        print(f"novos: {novos}")
        return novos, removidos

    def get_aluno_inputs(self):

        aluno_data = {
            "nome": self.ui.input_nome.text(),
            "data_nasc": self.ui.input_data.date(),
            "cpf": self.ui.input_cpf.text(),
            "email": self.ui.input_email.text(),
            "curso": self.ui.input_curso.currentData(),
            "cep": self.ui.input_cep.text(),
            "estado": self.ui.input_estado.currentText(),
            "cidade": self.ui.input_cidade.text(),
            "bairro": self.ui.input_bairro.text(),
            "logradouro": self.ui.input_logradouro.text(),
            "numero": self.ui.input_numero.text(),
            "telefones": self.model.get_data(),
        }

        return aluno_data
