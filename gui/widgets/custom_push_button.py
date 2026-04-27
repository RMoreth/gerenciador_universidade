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

from PySide6.QtWidgets import QPushButton
from PySide6.QtGui import QIcon, Qt


class CustomPushButton(QPushButton):
    def __init__(
            self,
            text="",
            height=40,
            minimum_width=50,
            text_padding=55,
            text_color="#c3ccdf",
            icon_path="",
            icon_color="#c3ccdf",
            btn_color="#2B2D31",
            btn_hover_color="#3A7BD5",
            btn_pressed_color="#1E1F22",
            is_active=False,

    ):
        super().__init__()

        # set default parameters

        self.setText(text)
        self.setMinimumHeight(height)
        self.setMaximumHeight(height)
        self.setCursor(Qt.PointingHandCursor)

        # set custom parameters

        self.minimun_width = minimum_width
        self.text_padding = text_padding
        self.text_color = text_color
        self.icon_path = icon_path
        self.icon_color = icon_color
        self.btn_color = btn_color
        self.btn_hover_color = btn_hover_color
        self.btn_pressed_color = btn_pressed_color
        self.is_active = is_active

        self.set_style(
            text_padding=self.text_padding,
            text_color=self.text_color,
            btn_color=self.btn_color,
            btn_hover_color=self.btn_hover_color,
            btn_pressed_color=self.btn_pressed_color,
            is_active=self.is_active,
        )

    def set_active(self, is_active_menu):
        self.set_style(
            text_padding=self.text_padding,
            text_color=self.text_color,
            btn_color=self.btn_color,
            btn_hover_color=self.btn_hover_color,
            btn_pressed_color=self.btn_pressed_color,
            is_active=is_active_menu,
        )
