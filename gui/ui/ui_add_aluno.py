# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'add_alunoFyciUJ.ui'
##
## Created by: Qt User Interface Compiler version 6.11.0
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QApplication, QComboBox, QDialog, QFormLayout,
    QFrame, QHBoxLayout, QHeaderView, QLabel,
    QLineEdit, QPushButton, QSizePolicy, QTableWidget,
    QTableWidgetItem, QVBoxLayout, QWidget)

class Ui_Dialog(object):
    def setupUi(self, Dialog):
        if not Dialog.objectName():
            Dialog.setObjectName(u"Dialog")
        Dialog.resize(1045, 729)
        self.verticalLayout = QVBoxLayout(Dialog)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.frame_dados_pessoais = QFrame(Dialog)
        self.frame_dados_pessoais.setObjectName(u"frame_dados_pessoais")
        self.frame_dados_pessoais.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_dados_pessoais.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_2 = QVBoxLayout(self.frame_dados_pessoais)
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.lb_cadastrar_aluno = QLabel(self.frame_dados_pessoais)
        self.lb_cadastrar_aluno.setObjectName(u"lb_cadastrar_aluno")

        self.verticalLayout_2.addWidget(self.lb_cadastrar_aluno)

        self.lb_dados_pessoais = QLabel(self.frame_dados_pessoais)
        self.lb_dados_pessoais.setObjectName(u"lb_dados_pessoais")

        self.verticalLayout_2.addWidget(self.lb_dados_pessoais)

        self.formLayout = QFormLayout()
        self.formLayout.setObjectName(u"formLayout")
        self.lb_nome = QLabel(self.frame_dados_pessoais)
        self.lb_nome.setObjectName(u"lb_nome")

        self.formLayout.setWidget(0, QFormLayout.ItemRole.LabelRole, self.lb_nome)

        self.input_nome = QLineEdit(self.frame_dados_pessoais)
        self.input_nome.setObjectName(u"input_nome")

        self.formLayout.setWidget(0, QFormLayout.ItemRole.FieldRole, self.input_nome)


        self.verticalLayout_2.addLayout(self.formLayout)

        self.horizontalLayout = QHBoxLayout()
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.formLayout_2 = QFormLayout()
        self.formLayout_2.setObjectName(u"formLayout_2")
        self.lb_cpf = QLabel(self.frame_dados_pessoais)
        self.lb_cpf.setObjectName(u"lb_cpf")

        self.formLayout_2.setWidget(0, QFormLayout.ItemRole.LabelRole, self.lb_cpf)

        self.input_cpf = QLineEdit(self.frame_dados_pessoais)
        self.input_cpf.setObjectName(u"input_cpf")

        self.formLayout_2.setWidget(0, QFormLayout.ItemRole.FieldRole, self.input_cpf)


        self.horizontalLayout.addLayout(self.formLayout_2)

        self.formLayout_3 = QFormLayout()
        self.formLayout_3.setObjectName(u"formLayout_3")
        self.lb_email = QLabel(self.frame_dados_pessoais)
        self.lb_email.setObjectName(u"lb_email")

        self.formLayout_3.setWidget(0, QFormLayout.ItemRole.LabelRole, self.lb_email)

        self.input_email = QLineEdit(self.frame_dados_pessoais)
        self.input_email.setObjectName(u"input_email")

        self.formLayout_3.setWidget(0, QFormLayout.ItemRole.FieldRole, self.input_email)


        self.horizontalLayout.addLayout(self.formLayout_3)


        self.verticalLayout_2.addLayout(self.horizontalLayout)


        self.verticalLayout.addWidget(self.frame_dados_pessoais)

        self.frame_endereco = QFrame(Dialog)
        self.frame_endereco.setObjectName(u"frame_endereco")
        self.frame_endereco.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_endereco.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_3 = QVBoxLayout(self.frame_endereco)
        self.verticalLayout_3.setObjectName(u"verticalLayout_3")
        self.lb_endereco = QLabel(self.frame_endereco)
        self.lb_endereco.setObjectName(u"lb_endereco")

        self.verticalLayout_3.addWidget(self.lb_endereco)

        self.horizontalLayout_2 = QHBoxLayout()
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.formLayout_4 = QFormLayout()
        self.formLayout_4.setObjectName(u"formLayout_4")
        self.lb_cep = QLabel(self.frame_endereco)
        self.lb_cep.setObjectName(u"lb_cep")

        self.formLayout_4.setWidget(0, QFormLayout.ItemRole.LabelRole, self.lb_cep)

        self.input_cep = QLineEdit(self.frame_endereco)
        self.input_cep.setObjectName(u"input_cep")

        self.formLayout_4.setWidget(0, QFormLayout.ItemRole.FieldRole, self.input_cep)

        self.lb_bairro = QLabel(self.frame_endereco)
        self.lb_bairro.setObjectName(u"lb_bairro")

        self.formLayout_4.setWidget(1, QFormLayout.ItemRole.LabelRole, self.lb_bairro)

        self.input_bairro = QLineEdit(self.frame_endereco)
        self.input_bairro.setObjectName(u"input_bairro")

        self.formLayout_4.setWidget(1, QFormLayout.ItemRole.FieldRole, self.input_bairro)


        self.horizontalLayout_2.addLayout(self.formLayout_4)

        self.formLayout_5 = QFormLayout()
        self.formLayout_5.setObjectName(u"formLayout_5")
        self.lb_estado = QLabel(self.frame_endereco)
        self.lb_estado.setObjectName(u"lb_estado")

        self.formLayout_5.setWidget(0, QFormLayout.ItemRole.LabelRole, self.lb_estado)

        self.lb_logradouro = QLabel(self.frame_endereco)
        self.lb_logradouro.setObjectName(u"lb_logradouro")

        self.formLayout_5.setWidget(1, QFormLayout.ItemRole.LabelRole, self.lb_logradouro)

        self.input_logradouro = QLineEdit(self.frame_endereco)
        self.input_logradouro.setObjectName(u"input_logradouro")

        self.formLayout_5.setWidget(1, QFormLayout.ItemRole.FieldRole, self.input_logradouro)

        self.input_estado = QComboBox(self.frame_endereco)
        self.input_estado.setObjectName(u"input_estado")

        self.formLayout_5.setWidget(0, QFormLayout.ItemRole.FieldRole, self.input_estado)


        self.horizontalLayout_2.addLayout(self.formLayout_5)

        self.formLayout_6 = QFormLayout()
        self.formLayout_6.setObjectName(u"formLayout_6")
        self.lb_cidade = QLabel(self.frame_endereco)
        self.lb_cidade.setObjectName(u"lb_cidade")

        self.formLayout_6.setWidget(0, QFormLayout.ItemRole.LabelRole, self.lb_cidade)

        self.input_cidade = QLineEdit(self.frame_endereco)
        self.input_cidade.setObjectName(u"input_cidade")

        self.formLayout_6.setWidget(0, QFormLayout.ItemRole.FieldRole, self.input_cidade)

        self.lb_numero = QLabel(self.frame_endereco)
        self.lb_numero.setObjectName(u"lb_numero")

        self.formLayout_6.setWidget(1, QFormLayout.ItemRole.LabelRole, self.lb_numero)

        self.input_numero = QLineEdit(self.frame_endereco)
        self.input_numero.setObjectName(u"input_numero")

        self.formLayout_6.setWidget(1, QFormLayout.ItemRole.FieldRole, self.input_numero)


        self.horizontalLayout_2.addLayout(self.formLayout_6)


        self.verticalLayout_3.addLayout(self.horizontalLayout_2)


        self.verticalLayout.addWidget(self.frame_endereco)

        self.frame_telefone = QFrame(Dialog)
        self.frame_telefone.setObjectName(u"frame_telefone")
        self.frame_telefone.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_telefone.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_4 = QVBoxLayout(self.frame_telefone)
        self.verticalLayout_4.setObjectName(u"verticalLayout_4")
        self.lb_telefones = QLabel(self.frame_telefone)
        self.lb_telefones.setObjectName(u"lb_telefones")

        self.verticalLayout_4.addWidget(self.lb_telefones)

        self.table_telefones = QTableWidget(self.frame_telefone)
        self.table_telefones.setObjectName(u"table_telefones")

        self.verticalLayout_4.addWidget(self.table_telefones)

        self.btn_adicionar_telefone = QPushButton(self.frame_telefone)
        self.btn_adicionar_telefone.setObjectName(u"btn_adicionar_telefone")

        self.verticalLayout_4.addWidget(self.btn_adicionar_telefone)

        self.btn_excluir_telefone = QPushButton(self.frame_telefone)
        self.btn_excluir_telefone.setObjectName(u"btn_excluir_telefone")

        self.verticalLayout_4.addWidget(self.btn_excluir_telefone)


        self.verticalLayout.addWidget(self.frame_telefone)

        self.horizontalLayout_3 = QHBoxLayout()
        self.horizontalLayout_3.setObjectName(u"horizontalLayout_3")
        self.btn_cancelar = QPushButton(Dialog)
        self.btn_cancelar.setObjectName(u"btn_cancelar")

        self.horizontalLayout_3.addWidget(self.btn_cancelar)

        self.btn_salvar = QPushButton(Dialog)
        self.btn_salvar.setObjectName(u"btn_salvar")

        self.horizontalLayout_3.addWidget(self.btn_salvar)


        self.verticalLayout.addLayout(self.horizontalLayout_3)


        self.retranslateUi(Dialog)

        QMetaObject.connectSlotsByName(Dialog)
    # setupUi

    def retranslateUi(self, Dialog):
        Dialog.setWindowTitle(QCoreApplication.translate("Dialog", u"Dialog", None))
        self.lb_cadastrar_aluno.setText(QCoreApplication.translate("Dialog", u"CADASTRAR ALUNO", None))
        self.lb_dados_pessoais.setText(QCoreApplication.translate("Dialog", u"dados pessoais ", None))
        self.lb_nome.setText(QCoreApplication.translate("Dialog", u"Nome completo:", None))
        self.lb_cpf.setText(QCoreApplication.translate("Dialog", u"CPF:", None))
        self.lb_email.setText(QCoreApplication.translate("Dialog", u"email:", None))
        self.lb_endereco.setText(QCoreApplication.translate("Dialog", u"Endereco", None))
        self.lb_cep.setText(QCoreApplication.translate("Dialog", u"cep", None))
        self.lb_bairro.setText(QCoreApplication.translate("Dialog", u"bairro", None))
        self.lb_estado.setText(QCoreApplication.translate("Dialog", u"estado", None))
        self.lb_logradouro.setText(QCoreApplication.translate("Dialog", u"logradouro", None))
        self.lb_cidade.setText(QCoreApplication.translate("Dialog", u"cidade", None))
        self.lb_numero.setText(QCoreApplication.translate("Dialog", u"numero", None))
        self.lb_telefones.setText(QCoreApplication.translate("Dialog", u"telefones", None))
        self.btn_adicionar_telefone.setText(QCoreApplication.translate("Dialog", u"adicionar telefone", None))
        self.btn_excluir_telefone.setText(QCoreApplication.translate("Dialog", u"Excluir selecionado", None))
        self.btn_cancelar.setText(QCoreApplication.translate("Dialog", u"Cancelar", None))
        self.btn_salvar.setText(QCoreApplication.translate("Dialog", u"Salvar", None))
    # retranslateUi

