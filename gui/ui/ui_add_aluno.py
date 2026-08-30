# -*- coding: utf-8 -*-

################################################################################
# Form generated from reading UI file 'add_alunoSfWfzK.ui'
##
# Created by: Qt User Interface Compiler version 6.11.0
##
# WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
                            QMetaObject, QObject, QPoint, QRect,
                            QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
                           QFont, QFontDatabase, QGradient, QIcon,
                           QImage, QKeySequence, QLinearGradient, QPainter,
                           QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QApplication, QComboBox, QDateEdit, QDialog,
                               QFormLayout, QFrame, QHBoxLayout, QHeaderView,
                               QLabel, QLineEdit, QPushButton, QSizePolicy,
                               QTableView, QVBoxLayout, QWidget)


class Ui_add_aluno_dialog(object):
    def setupUi(self, add_aluno_dialog):
        if not add_aluno_dialog.objectName():
            add_aluno_dialog.setObjectName(u"add_aluno_dialog")
        add_aluno_dialog.resize(852, 692)
        self.verticalLayout = QVBoxLayout(add_aluno_dialog)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.lb_cadastrar_aluno = QLabel(add_aluno_dialog)
        self.lb_cadastrar_aluno.setObjectName(u"lb_cadastrar_aluno")

        self.verticalLayout.addWidget(self.lb_cadastrar_aluno)

        self.input_curso = QComboBox(add_aluno_dialog)
        self.input_curso.setObjectName(u"input_curso")

        self.verticalLayout.addWidget(self.input_curso)

        self.frame_dados_pessoais = QFrame(add_aluno_dialog)
        self.frame_dados_pessoais.setObjectName(u"frame_dados_pessoais")
        self.frame_dados_pessoais.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_dados_pessoais.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_2 = QVBoxLayout(self.frame_dados_pessoais)
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.lb_dados_pessoais = QLabel(self.frame_dados_pessoais)
        self.lb_dados_pessoais.setObjectName(u"lb_dados_pessoais")

        self.verticalLayout_2.addWidget(self.lb_dados_pessoais)

        self.HLayout_nome_data = QHBoxLayout()
        self.HLayout_nome_data.setObjectName(u"HLayout_nome_data")
        self.FLayout_nome = QFormLayout()
        self.FLayout_nome.setObjectName(u"FLayout_nome")
        self.lb_nome = QLabel(self.frame_dados_pessoais)
        self.lb_nome.setObjectName(u"lb_nome")

        self.FLayout_nome.setWidget(
            0, QFormLayout.ItemRole.LabelRole, self.lb_nome)

        self.input_nome = QLineEdit(self.frame_dados_pessoais)
        self.input_nome.setObjectName(u"input_nome")

        self.FLayout_nome.setWidget(
            0, QFormLayout.ItemRole.FieldRole, self.input_nome)

        self.HLayout_nome_data.addLayout(self.FLayout_nome)

        self.FLayout_data = QFormLayout()
        self.FLayout_data.setObjectName(u"FLayout_data")
        self.lb_data = QLabel(self.frame_dados_pessoais)
        self.lb_data.setObjectName(u"lb_data")

        self.FLayout_data.setWidget(
            0, QFormLayout.ItemRole.LabelRole, self.lb_data)

        self.input_data = QDateEdit(self.frame_dados_pessoais)
        self.input_data.setObjectName(u"input_data")

        self.FLayout_data.setWidget(
            0, QFormLayout.ItemRole.FieldRole, self.input_data)

        self.HLayout_nome_data.addLayout(self.FLayout_data)

        self.verticalLayout_2.addLayout(self.HLayout_nome_data)

        self.HLayout_cpf_email = QHBoxLayout()
        self.HLayout_cpf_email.setObjectName(u"HLayout_cpf_email")
        self.FLayout_cpf = QFormLayout()
        self.FLayout_cpf.setObjectName(u"FLayout_cpf")
        self.lb_cpf = QLabel(self.frame_dados_pessoais)
        self.lb_cpf.setObjectName(u"lb_cpf")

        self.FLayout_cpf.setWidget(
            0, QFormLayout.ItemRole.LabelRole, self.lb_cpf)

        self.input_cpf = QLineEdit(self.frame_dados_pessoais)
        self.input_cpf.setObjectName(u"input_cpf")

        self.FLayout_cpf.setWidget(
            0, QFormLayout.ItemRole.FieldRole, self.input_cpf)

        self.HLayout_cpf_email.addLayout(self.FLayout_cpf)

        self.FLayout_email = QFormLayout()
        self.FLayout_email.setObjectName(u"FLayout_email")
        self.lb_email = QLabel(self.frame_dados_pessoais)
        self.lb_email.setObjectName(u"lb_email")

        self.FLayout_email.setWidget(
            0, QFormLayout.ItemRole.LabelRole, self.lb_email)

        self.input_email = QLineEdit(self.frame_dados_pessoais)
        self.input_email.setObjectName(u"input_email")

        self.FLayout_email.setWidget(
            0, QFormLayout.ItemRole.FieldRole, self.input_email)

        self.HLayout_cpf_email.addLayout(self.FLayout_email)

        self.verticalLayout_2.addLayout(self.HLayout_cpf_email)

        self.verticalLayout.addWidget(self.frame_dados_pessoais)

        self.frame_endereco = QFrame(add_aluno_dialog)
        self.frame_endereco.setObjectName(u"frame_endereco")
        self.frame_endereco.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_endereco.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_3 = QVBoxLayout(self.frame_endereco)
        self.verticalLayout_3.setObjectName(u"verticalLayout_3")
        self.lb_endereco = QLabel(self.frame_endereco)
        self.lb_endereco.setObjectName(u"lb_endereco")

        self.verticalLayout_3.addWidget(self.lb_endereco)

        self.HLayout_endereco_1 = QHBoxLayout()
        self.HLayout_endereco_1.setObjectName(u"HLayout_endereco_1")
        self.lb_cep = QLabel(self.frame_endereco)
        self.lb_cep.setObjectName(u"lb_cep")

        self.HLayout_endereco_1.addWidget(self.lb_cep)

        self.input_cep = QLineEdit(self.frame_endereco)
        self.input_cep.setObjectName(u"input_cep")

        self.HLayout_endereco_1.addWidget(self.input_cep)

        self.lb_estado = QLabel(self.frame_endereco)
        self.lb_estado.setObjectName(u"lb_estado")

        self.HLayout_endereco_1.addWidget(self.lb_estado)

        self.input_estado = QComboBox(self.frame_endereco)
        self.input_estado.setObjectName(u"input_estado")

        self.HLayout_endereco_1.addWidget(self.input_estado)

        self.lb_cidade = QLabel(self.frame_endereco)
        self.lb_cidade.setObjectName(u"lb_cidade")

        self.HLayout_endereco_1.addWidget(self.lb_cidade)

        self.input_cidade = QLineEdit(self.frame_endereco)
        self.input_cidade.setObjectName(u"input_cidade")

        self.HLayout_endereco_1.addWidget(self.input_cidade)

        self.verticalLayout_3.addLayout(self.HLayout_endereco_1)

        self.hLayout_endereco_2 = QHBoxLayout()
        self.hLayout_endereco_2.setObjectName(u"hLayout_endereco_2")
        self.lb_bairro = QLabel(self.frame_endereco)
        self.lb_bairro.setObjectName(u"lb_bairro")

        self.hLayout_endereco_2.addWidget(self.lb_bairro)

        self.input_bairro = QLineEdit(self.frame_endereco)
        self.input_bairro.setObjectName(u"input_bairro")

        self.hLayout_endereco_2.addWidget(self.input_bairro)

        self.lb_logradouro = QLabel(self.frame_endereco)
        self.lb_logradouro.setObjectName(u"lb_logradouro")

        self.hLayout_endereco_2.addWidget(self.lb_logradouro)

        self.input_logradouro = QLineEdit(self.frame_endereco)
        self.input_logradouro.setObjectName(u"input_logradouro")

        self.hLayout_endereco_2.addWidget(self.input_logradouro)

        self.lb_numero = QLabel(self.frame_endereco)
        self.lb_numero.setObjectName(u"lb_numero")

        self.hLayout_endereco_2.addWidget(self.lb_numero)

        self.input_numero = QLineEdit(self.frame_endereco)
        self.input_numero.setObjectName(u"input_numero")

        self.hLayout_endereco_2.addWidget(self.input_numero)

        self.verticalLayout_3.addLayout(self.hLayout_endereco_2)

        self.verticalLayout.addWidget(self.frame_endereco)

        self.frame_telefone = QFrame(add_aluno_dialog)
        self.frame_telefone.setObjectName(u"frame_telefone")
        self.frame_telefone.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_telefone.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_4 = QVBoxLayout(self.frame_telefone)
        self.verticalLayout_4.setObjectName(u"verticalLayout_4")
        self.lb_telefones = QLabel(self.frame_telefone)
        self.lb_telefones.setObjectName(u"lb_telefones")

        self.verticalLayout_4.addWidget(self.lb_telefones)

        self.table_telefones = QTableView(self.frame_telefone)
        self.table_telefones.setObjectName(u"table_telefones")

        self.verticalLayout_4.addWidget(self.table_telefones)

        self.HLayout_btn_telefone = QHBoxLayout()
        self.HLayout_btn_telefone.setObjectName(u"HLayout_btn_telefone")
        self.btn_excluir_telefone = QPushButton(self.frame_telefone)
        self.btn_excluir_telefone.setObjectName(u"btn_excluir_telefone")

        self.HLayout_btn_telefone.addWidget(self.btn_excluir_telefone)

        self.btn_adicionar_telefone = QPushButton(self.frame_telefone)
        self.btn_adicionar_telefone.setObjectName(u"btn_adicionar_telefone")

        self.HLayout_btn_telefone.addWidget(self.btn_adicionar_telefone)

        self.verticalLayout_4.addLayout(self.HLayout_btn_telefone)

        self.verticalLayout.addWidget(self.frame_telefone)

        self.HLayout_btn_page = QHBoxLayout()
        self.HLayout_btn_page.setObjectName(u"HLayout_btn_page")
        self.btn_cancelar = QPushButton(add_aluno_dialog)
        self.btn_cancelar.setObjectName(u"btn_cancelar")

        self.HLayout_btn_page.addWidget(self.btn_cancelar)

        self.btn_salvar = QPushButton(add_aluno_dialog)
        self.btn_salvar.setObjectName(u"btn_salvar")

        self.HLayout_btn_page.addWidget(self.btn_salvar)

        self.verticalLayout.addLayout(self.HLayout_btn_page)

        self.retranslateUi(add_aluno_dialog)

        QMetaObject.connectSlotsByName(add_aluno_dialog)
    # setupUi

    def retranslateUi(self, add_aluno_dialog):
        add_aluno_dialog.setWindowTitle(
            QCoreApplication.translate("add_aluno_dialog", u"Dialog", None))
        self.lb_cadastrar_aluno.setText(QCoreApplication.translate(
            "add_aluno_dialog", u"CADASTRAR ALUNO", None))
        self.lb_dados_pessoais.setText(QCoreApplication.translate(
            "add_aluno_dialog", u"Dados Pessoais ", None))
        self.lb_nome.setText(QCoreApplication.translate(
            "add_aluno_dialog", u"Nome completo:", None))
        self.lb_data.setText(QCoreApplication.translate(
            "add_aluno_dialog", u"Data de Nascimento:", None))
        self.lb_cpf.setText(QCoreApplication.translate(
            "add_aluno_dialog", u"CPF:", None))
        self.lb_email.setText(QCoreApplication.translate(
            "add_aluno_dialog", u"E-mail:", None))
        self.lb_endereco.setText(QCoreApplication.translate(
            "add_aluno_dialog", u"Endereco", None))
        self.lb_cep.setText(QCoreApplication.translate(
            "add_aluno_dialog", u"CEP:", None))
        self.lb_estado.setText(QCoreApplication.translate(
            "add_aluno_dialog", u"Estado:", None))
        self.lb_cidade.setText(QCoreApplication.translate(
            "add_aluno_dialog", u"Cidade:", None))
        self.lb_bairro.setText(QCoreApplication.translate(
            "add_aluno_dialog", u"Bairro:", None))
        self.lb_logradouro.setText(QCoreApplication.translate(
            "add_aluno_dialog", u"Logradouro:", None))
        self.lb_numero.setText(QCoreApplication.translate(
            "add_aluno_dialog", u"N\u00famero:", None))
        self.lb_telefones.setText(QCoreApplication.translate(
            "add_aluno_dialog", u"Telefones", None))
        self.btn_excluir_telefone.setText(QCoreApplication.translate(
            "add_aluno_dialog", u"Excluir selecionado", None))
        self.btn_adicionar_telefone.setText(QCoreApplication.translate(
            "add_aluno_dialog", u"Adicionar telefone", None))
        self.btn_cancelar.setText(QCoreApplication.translate(
            "add_aluno_dialog", u"Cancelar", None))
        self.btn_salvar.setText(QCoreApplication.translate(
            "add_aluno_dialog", u"Salvar", None))
    # retranslateUi
