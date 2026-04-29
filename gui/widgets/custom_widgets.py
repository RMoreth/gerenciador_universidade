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
from PySide6.QtGui import QIcon, QPainter, QPixmap, Qt
from PySide6.QtCore import QRect
from utils.paths import BASE_DIR, GUI_DIR, ICONS_DIR


class CustomPushButton(QPushButton):
    def __init__(
            self,
            text="",
            height=40,
            minimum_width=50,
            text_padding=55,
            text_color="#FFFFFF",
            icon_path="",
            icon_color="#9597A0",
            btn_color="#181A1B",
            btn_hover_color="#3A3D42",
            btn_pressed_color="#202225",
            accent="#4C9AFF",
            is_active=False,

    ):
        super().__init__()

        # set default parameters

        self.setText(text)
        self.setMinimumHeight(height)
        self.setMaximumHeight(height)
        self.setCursor(Qt.PointingHandCursor)

        # set custom parameters

        self.minimum_width = minimum_width
        self.text_padding = text_padding
        self.text_color = text_color
        self.icon_path = icon_path
        self.icon_color = icon_color
        self.btn_color = btn_color
        self.btn_hover_color = btn_hover_color
        self.btn_pressed_color = btn_pressed_color
        self.accent = accent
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

    def set_style(
            self,
            text_padding=55,
            text_color='#FFFFFF',
            btn_color='#2B2D31',
            btn_hover_color='#3A3D42',
            btn_pressed_color='#202225',
            is_active=False,


    ):
        style = f"""
        QPushButton {{
            color: {text_color};
            background-color: {btn_color};
            padding-left: {text_padding}px;
            text-align: left;
            border: none;
        }}
        QPushButton:hover {{
            background-color: {btn_hover_color}
        }}
        QPushButton:pressed {{
            background-color: {btn_pressed_color}
        }}
        """

        active_style = f"""
        QPushButton {{
            background-color: {btn_hover_color};
            border-left: 4px solid {self.accent}
        }}
        """
        if not is_active:
            self.setStyleSheet(style)

        else:
            self.setStyleSheet(style + active_style)

    def paintEvent(self, event):

        super().paintEvent(event)

        qp = QPainter()
        qp.begin(self)
        qp.setRenderHint(QPainter.Antialiasing)
        qp.setPen(Qt.NoPen)

        rect = QRect(0, 0, self.minimum_width, self.height())

        self.draw_icon(qp, self.icon_path, rect, self.icon_color)

        qp.end()

    def draw_icon(self, qp, image, rect, color):
        icon = ICONS_DIR / image
        pixmap = QPixmap(str(icon))

        if pixmap.isNull():
            return

        image = pixmap.toImage()

        # Draw icon
        painter = QPainter(image)
        painter.setCompositionMode(QPainter.CompositionMode_SourceIn)
        painter.fillRect(image.rect(), color)
        painter.end()

        tinted = QPixmap.fromImage(image)
        qp.drawPixmap(
            (rect.width() - tinted.width()) / 2,
            (rect.height() - tinted.height()) / 2,
            tinted
        )
