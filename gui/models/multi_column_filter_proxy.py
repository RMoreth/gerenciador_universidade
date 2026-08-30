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

from PySide6.QtCore import QSortFilterProxyModel


class MultiColumnFilterProxy(QSortFilterProxyModel):
    def __init__(self, columns=None):
        super().__init__()
        self.columns = columns or []
        self.search_text = ""
        self.curso_filter = ""
        self.status_filter = ""

    def filterAcceptsRow(self, source_row, source_parent):
        model = self.sourceModel()

        # text filter

        text_ok = False

        if not self.search_text:
            text_ok = True
        else:
            for column in self.columns:

                value = str(
                    model.index(source_row, column).data()
                ).lower()

                if self.search_text in value:
                    text_ok = True
                    break

        # curso filter

        curso = str(
            model.index(source_row, 5).data()
        ).lower()

        curso_ok = (
            not self.curso_filter
            or self.curso_filter == "todos os cursos"
            or curso == self.curso_filter
        )

        status = str(
            model.index(source_row, 6).data()
        ).lower()

        status_ok = (
            not self.status_filter
            or self.status_filter == "todos os status"
            or status == self.status_filter
        )

        return text_ok and curso_ok and status_ok

    def set_search_text(self, text):
        self.search_text = text.lower()
        self.invalidateFilter()

    def set_curso_filter(self, curso):
        self.curso_filter = curso.lower()
        self.invalidateFilter()

    def set_status_filter(self, status):
        self.status_filter = status.lower()
        self.invalidateFilter()
