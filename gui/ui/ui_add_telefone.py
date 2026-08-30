# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'add_telefone_dialogpQrlAq.ui'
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
from PySide6.QtWidgets import (QAbstractButton, QApplication, QComboBox, QDialog,
    QDialogButtonBox, QFormLayout, QLabel, QLineEdit,
    QSizePolicy, QVBoxLayout, QWidget)

class Ui_add_telefone_dialog(object):
    def setupUi(self, add_telefone_dialog):
        if not add_telefone_dialog.objectName():
            add_telefone_dialog.setObjectName(u"add_telefone_dialog")
        add_telefone_dialog.resize(240, 122)
        self.verticalLayout = QVBoxLayout(add_telefone_dialog)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.lb_title = QLabel(add_telefone_dialog)
        self.lb_title.setObjectName(u"lb_title")

        self.verticalLayout.addWidget(self.lb_title)

        self.FLayout = QFormLayout()
        self.FLayout.setObjectName(u"FLayout")
        self.lb_numero = QLabel(add_telefone_dialog)
        self.lb_numero.setObjectName(u"lb_numero")

        self.FLayout.setWidget(0, QFormLayout.ItemRole.LabelRole, self.lb_numero)

        self.input_numero = QLineEdit(add_telefone_dialog)
        self.input_numero.setObjectName(u"input_numero")

        self.FLayout.setWidget(0, QFormLayout.ItemRole.FieldRole, self.input_numero)

        self.lb_prioridade = QLabel(add_telefone_dialog)
        self.lb_prioridade.setObjectName(u"lb_prioridade")

        self.FLayout.setWidget(1, QFormLayout.ItemRole.LabelRole, self.lb_prioridade)

        self.combobox_prioridade = QComboBox(add_telefone_dialog)
        self.combobox_prioridade.setObjectName(u"combobox_prioridade")

        self.FLayout.setWidget(1, QFormLayout.ItemRole.FieldRole, self.combobox_prioridade)


        self.verticalLayout.addLayout(self.FLayout)

        self.buttonBox = QDialogButtonBox(add_telefone_dialog)
        self.buttonBox.setObjectName(u"buttonBox")
        self.buttonBox.setOrientation(Qt.Orientation.Horizontal)
        self.buttonBox.setStandardButtons(QDialogButtonBox.StandardButton.Cancel|QDialogButtonBox.StandardButton.Save)
        self.buttonBox.setCenterButtons(True)

        self.verticalLayout.addWidget(self.buttonBox)


        self.retranslateUi(add_telefone_dialog)
        self.buttonBox.accepted.connect(add_telefone_dialog.accept)
        self.buttonBox.rejected.connect(add_telefone_dialog.reject)

        QMetaObject.connectSlotsByName(add_telefone_dialog)
    # setupUi

    def retranslateUi(self, add_telefone_dialog):
        add_telefone_dialog.setWindowTitle(QCoreApplication.translate("add_telefone_dialog", u"Dialog", None))
        self.lb_title.setText(QCoreApplication.translate("add_telefone_dialog", u"ADICIONAR TELEFONE", None))
        self.lb_numero.setText(QCoreApplication.translate("add_telefone_dialog", u"N\u00famero:", None))
        self.lb_prioridade.setText(QCoreApplication.translate("add_telefone_dialog", u"Prioridade:", None))
    # retranslateUi

