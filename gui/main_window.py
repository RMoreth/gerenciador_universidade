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
from PySide6.QtWidgets import QFrame, QHBoxLayout, QPushButton, QSizePolicy, QSpacerItem, QVBoxLayout, QWidget

from utils.style import refresh_style

# MAIN WINDOW


class MainWindowUI(object):
    def setup_ui(self, parent):
        if not parent.objectName():
            parent.setObjectName("MainWindow")

        # SET INITIAL PARAMETERS
        parent.resize(1200, 720)
        parent.setMinimumSize(960, 540)

        # CREATE CENTRAL WIDGET
        self.central_widget = QWidget()

        # SET CENTRAL WIDGET
        parent.setCentralWidget(self.central_widget)

        # CREATE MAIN LAYOUT
        self.main_layout = QHBoxLayout(self.central_widget)
        self.main_layout.setContentsMargins(0, 0, 0, 0)
        self.main_layout.setSpacing(0)

        # LEFT MENU
        self.left_menu = QFrame()
        self.left_menu.setObjectName("menu")
        self.left_menu.setMaximumWidth(50)
        self.left_menu.setMinimumWidth(50)
        self.left_menu.setStyleSheet("background-color: #181A1B;")

        # LEFT MENU LAYOUT
        self.left_menu_layout = QVBoxLayout(self.left_menu)
        self.left_menu_layout.setContentsMargins(0, 0, 0, 0)
        self.left_menu_layout.setSpacing(0)

        # TOP FRAME MENU

        self.left_menu_top_frame = QFrame()
        self.left_menu_top_frame.setStyleSheet("background-color: #3A7BD5;")
        self.left_menu_top_frame.setMinimumHeight(40)
        self.left_menu_top_frame.setObjectName("left_menu_top_frame")

        # TOP FRAME LAYOUT
        self.left_menu_top_layout = QVBoxLayout(self.left_menu_top_frame)
        self.left_menu_top_layout.setContentsMargins(0, 0, 0, 0)
        self.left_menu_top_layout.setSpacing(0)

        # TOP MENU BTNS
        self.toggle_btn = QPushButton(
            text="Ocultar menu",
        )

        self.page_aluno_btn = QPushButton(
            text="Página do aluno",
        )

        self.page_professor_btn = QPushButton(
            text="Página do professor",
        )
        self.page_curso_btn = QPushButton(
            text="Página do curso",
        )
        self.page_departamento_btn = QPushButton(
            text="Página do departamento",
        )
        self.page_disciplina_btn = QPushButton(
            text="Página da disciplina",
        )
        self.page_turma_btn = QPushButton(
            text="Página da turma",
        )

        # ADD TOP MENU BTNS TO TOP FRAME LAYOUT
        self.left_menu_top_layout.addWidget(self.toggle_btn)
        self.left_menu_top_layout.addWidget(self.page_aluno_btn)
        self.left_menu_top_layout.addWidget(self.page_professor_btn)
        self.left_menu_top_layout.addWidget(self.page_curso_btn)
        self.left_menu_top_layout.addWidget(self.page_departamento_btn)
        self.left_menu_top_layout.addWidget(self.page_disciplina_btn)
        self.left_menu_top_layout.addWidget(self.page_turma_btn)

        # MENU SPACER
        self.left_menu_spacer = QSpacerItem(
            20, 20, QSizePolicy.Minimum, QSizePolicy.Expanding)

        # BOTTOM FRAME MENU
        self.left_menu_bottom_frame = QFrame()
        self.left_menu_bottom_frame.setStyleSheet("background-color: #383a3d;")
        self.left_menu_bottom_frame.setMinimumHeight(40)
        self.left_menu_bottom_frame.setObjectName("left_menu_bottom_frame")

        # ADD WIDGETS TO LEFT MENU LAYOUT
        self.left_menu_layout.addWidget(self.left_menu_top_frame)
        self.left_menu_layout.addItem(self.left_menu_spacer)
        self.left_menu_layout.addWidget(self.left_menu_bottom_frame)

        # CONTENT
        self.content = QFrame()
        self.content.setObjectName("content")
        self.content.setStyleSheet("background-color: #2B2D31;")
        # ADD WIDTGETS TO MAIN LAYOUT
        self.main_layout.addWidget(self.left_menu)
        self.main_layout.addWidget(self.content)

        # DEBUG TEMPORARIO #TODO - REMOVER
