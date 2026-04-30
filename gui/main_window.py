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
from PySide6.QtWidgets import QFrame, QHBoxLayout, QLabel, QSizePolicy, QSpacerItem, QStackedWidget, QVBoxLayout, QWidget
from PySide6.QtGui import Qt
from utils.colors import Colors
from utils.style import refresh_style

# IMPORT CUSTOM WIDGETS

from gui.widgets.custom_widgets import CustomPushButton

from gui.views.page_aluno import PageAluno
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
        self.left_menu.setStyleSheet(
            f"background-color: {Colors.COLOR_BG_SECONDARY};")

        # LEFT MENU LAYOUT
        self.left_menu_layout = QVBoxLayout(self.left_menu)
        self.left_menu_layout.setContentsMargins(0, 0, 0, 0)
        self.left_menu_layout.setSpacing(0)

        # TOP FRAME MENU

        self.left_menu_top_frame = QFrame()
        self.left_menu_top_frame.setStyleSheet("background-color: red  ;")
        self.left_menu_top_frame.setMinimumHeight(40)
        self.left_menu_top_frame.setObjectName("left_menu_top_frame")

        # TOP FRAME LAYOUT
        self.left_menu_top_layout = QVBoxLayout(self.left_menu_top_frame)
        self.left_menu_top_layout.setContentsMargins(0, 0, 0, 0)
        self.left_menu_top_layout.setSpacing(0)

        # TOP MENU BTNS
        self.toggle_btn = CustomPushButton(
            text="Ocultar",
            icon_path='menu.png',

        )
        self.page_home_btn = CustomPushButton(
            text="Home",
            icon_path='home.png',

        )
        self.page_aluno_btn = CustomPushButton(
            text="Aluno",
            icon_path='aluno.png',
            accent="#00C896",



        )

        self.page_professor_btn = CustomPushButton(
            text="Professor",
            icon_path='professor.png',
            accent="#FFB020",
            is_active=True,




        )
        self.page_curso_btn = CustomPushButton(
            text="Curso",
            icon_path='curso.png',
            accent="#A66CFF",




        )
        self.page_departamento_btn = CustomPushButton(
            text="Departamento",
            icon_path='departamento.png',
            accent="#FF5C8A",




        )
        self.page_disciplina_btn = CustomPushButton(
            text="Disciplina",
            icon_path='disciplina.png',
            accent="#FFD166",



        )
        self.page_turma_btn = CustomPushButton(
            text="Turma",
            icon_path='turma.png',
            accent="#00B8D9",




        )

        # ADD TOP MENU BTNS TO TOP FRAME LAYOUT
        self.left_menu_top_layout.addWidget(self.toggle_btn)
        self.left_menu_top_layout.addWidget(self.page_home_btn)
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
        self.left_menu_bottom_frame.setMinimumHeight(40)
        self.left_menu_bottom_frame.setObjectName("left_menu_bottom_frame")

        self.left_menu_bottom_layout = QVBoxLayout(self.left_menu_bottom_frame)
        self.left_menu_bottom_layout.setContentsMargins(0, 0, 0, 0)
        self.left_menu_bottom_layout.setSpacing(0)

        # SETTINGS BTN
        self.settings_btn = CustomPushButton(
            text="Configurações",
            icon_path='setting.png',
            accent="#9E9E9E",
            is_active=True,
        )

        self.left_menu_bottom_layout.addChildWidget(self.settings_btn)

        # LABEL VERSION

        self.left_menu_label_version = QLabel("v0.0.1")
        self.left_menu_label_version.setAlignment(Qt.AlignCenter)
        self.left_menu_label_version.setMinimumHeight(30)
        self.left_menu_label_version.setMaximumHeight(30)
        self.left_menu_label_version.setStyleSheet(
            f"color: {Colors.COLOR_TEXT_SECONDARY}; background-color: {Colors.COLOR_BG_SECONDARY};")

        # ADD WIDGETS TO LEFT MENU LAYOUT
        self.left_menu_layout.addWidget(self.left_menu_top_frame)
        self.left_menu_layout.addItem(self.left_menu_spacer)
        self.left_menu_layout.addWidget(self.left_menu_bottom_frame)
        self.left_menu_layout.addWidget(self.left_menu_label_version)

        # CONTENT
        self.content = QFrame()
        self.content.setObjectName("content")
        self.content.setStyleSheet(
            f"background-color: {Colors.COLOR_BG_PRIMARY};")

        # CONTENT LAYOUT

        self.content_layout = QVBoxLayout(self.content)
        self.content_layout.setContentsMargins(0, 0, 0, 0)
        self.content_layout.setSpacing(0)

        # APLICATION PAGES

        self.pages = QStackedWidget()
        self.page_aluno = PageAluno()
        self.page_aluno.setObjectName("pagealuno")
        self.pages.addWidget(self.page_aluno)

        # BOTTOM BAR

        self.bottom_bar = QFrame()
        self.bottom_bar.setMaximumHeight(30)
        self.bottom_bar.setMinimumHeight(30)
        self.bottom_bar.setStyleSheet(
            f"background-color: {Colors.COLOR_BG_TERTIARY}; color: {Colors.COLOR_TEXT_SECONDARY}")

        self.bottom_bar_layout = QHBoxLayout(self.bottom_bar)
        self.bottom_bar_layout.setContentsMargins(10, 0, 10, 0)

        # LEFT LABEL

        self.bottom_label_left = QLabel("Criado por: Ricardo A. Moreth")

        # TOP SPACER

        self.bottom_spacer = QSpacerItem(
            20, 20, QSizePolicy.Expanding, QSizePolicy.Minimum)

        # RIGHT LABEL

        self.bottom_label_right = QLabel("© 2026")

        # ADD TO LAYOUT

        self.bottom_bar_layout.addWidget(self.bottom_label_left)
        self.bottom_bar_layout.addItem(self.bottom_spacer)
        self.bottom_bar_layout.addWidget(self.bottom_label_right)

        # ADD TO CONTENT LAYOUT

        self.content_layout.addWidget(self.pages)
        self.content_layout.addWidget(self.bottom_bar)

        # ADD WIDTGETS TO MAIN LAYOUT
        self.main_layout.addWidget(self.left_menu)
        self.main_layout.addWidget(self.content)

    def apply_post_styles(self):
        self.page_aluno.apply_placeholder()

        # DEBUG TEMPORARIO #TODO - REMOVER
