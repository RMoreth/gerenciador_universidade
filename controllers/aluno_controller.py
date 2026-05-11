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

from models.aluno_table_model import AlunoTableModel
from database.aluno_dao import AlunoDAO


class AlunoController:
    def __init__(self, db_manager):
        self.aluno_dao = AlunoDAO(db_manager)
        self.model = AlunoTableModel([])

    def alunos_model_load(self):
        dados = self.aluno_dao.get_all()

        self.model.att_data(dados)

        return self.model
