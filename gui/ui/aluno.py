# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'designergvHtWp.ui'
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
from PySide6.QtWidgets import (QApplication, QComboBox, QFrame, QHBoxLayout,
    QHeaderView, QLabel, QLineEdit, QPushButton,
    QSizePolicy, QSpacerItem, QTableView, QVBoxLayout,
    QWidget)

class Ui_PageAluno(object):
    def setupUi(self, PageAluno):
        if not PageAluno.objectName():
            PageAluno.setObjectName(u"PageAluno")
        PageAluno.resize(734, 609)
        self.verticalLayout = QVBoxLayout(PageAluno)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.frame_top_aluno = QFrame(PageAluno)
        self.frame_top_aluno.setObjectName(u"frame_top_aluno")
        self.frame_top_aluno.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_top_aluno.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout = QHBoxLayout(self.frame_top_aluno)
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.horizontalLayout.setContentsMargins(0, 15, 0, 15)
        self.label_top_aluno = QLabel(self.frame_top_aluno)
        self.label_top_aluno.setObjectName(u"label_top_aluno")
        font = QFont()
        font.setPointSize(18)
        self.label_top_aluno.setFont(font)
        self.label_top_aluno.setStyleSheet(u"")

        self.horizontalLayout.addWidget(self.label_top_aluno)

        self.spacer_top_aluno = QSpacerItem(789, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout.addItem(self.spacer_top_aluno)

        self.btn_add_aluno = QPushButton(self.frame_top_aluno)
        self.btn_add_aluno.setObjectName(u"btn_add_aluno")
        self.btn_add_aluno.setStyleSheet(u"")

        self.horizontalLayout.addWidget(self.btn_add_aluno)


        self.verticalLayout.addWidget(self.frame_top_aluno)

        self.frame_search_aluno = QFrame(PageAluno)
        self.frame_search_aluno.setObjectName(u"frame_search_aluno")
        self.frame_search_aluno.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_search_aluno.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_2 = QHBoxLayout(self.frame_search_aluno)
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.horizontalLayout_2.setContentsMargins(0, 0, 0, 0)
        self.search_input = QLineEdit(self.frame_search_aluno)
        self.search_input.setObjectName(u"search_input")
        self.search_input.setStyleSheet(u"")
        self.search_input.setFrame(True)
        self.search_input.setEchoMode(QLineEdit.EchoMode.Normal)
        self.search_input.setDragEnabled(False)
        self.search_input.setCursorMoveStyle(Qt.CursorMoveStyle.LogicalMoveStyle)

        self.horizontalLayout_2.addWidget(self.search_input)

        self.search_spacer = QSpacerItem(366, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_2.addItem(self.search_spacer)

        self.combobox_curso = QComboBox(self.frame_search_aluno)
        self.combobox_curso.setObjectName(u"combobox_curso")

        self.horizontalLayout_2.addWidget(self.combobox_curso)

        self.combobox_departamento = QComboBox(self.frame_search_aluno)
        self.combobox_departamento.setObjectName(u"combobox_departamento")

        self.horizontalLayout_2.addWidget(self.combobox_departamento)

        self.combobox_ativo = QComboBox(self.frame_search_aluno)
        self.combobox_ativo.setObjectName(u"combobox_ativo")

        self.horizontalLayout_2.addWidget(self.combobox_ativo)

        self.search_input.raise_()
        self.combobox_curso.raise_()
        self.combobox_ativo.raise_()
        self.combobox_departamento.raise_()

        self.verticalLayout.addWidget(self.frame_search_aluno)

        self.tableview_alunos = QTableView(PageAluno)
        self.tableview_alunos.setObjectName(u"tableview_alunos")
        self.tableview_alunos.setAutoFillBackground(False)

        self.verticalLayout.addWidget(self.tableview_alunos)


        self.retranslateUi(PageAluno)

        QMetaObject.connectSlotsByName(PageAluno)
    # setupUi

    def retranslateUi(self, PageAluno):
        PageAluno.setWindowTitle(QCoreApplication.translate("PageAluno", u"Form", None))
        self.label_top_aluno.setText(QCoreApplication.translate("PageAluno", u"Alunos", None))
        self.btn_add_aluno.setText(QCoreApplication.translate("PageAluno", u"Adicionar aluno", None))
        self.search_input.setPlaceholderText(QCoreApplication.translate("PageAluno", u"Procure por nome ou ID de alunos", None))
    # retranslateUi

