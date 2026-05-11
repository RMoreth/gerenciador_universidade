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

class AlunoDAO:
    def __init__(self, db_manager):
        self.db_manager = db_manager

    def get_all(self):

        query = """SELECT
                    id_aluno,
                    a.nome,
                    email,
                    cpf,
                    data_nasc,
                    c.nome AS curso,
                    status_matricula
                FROM aluno a
                JOIN curso c ON a.id_curso = c.id_curso
                ORDER BY a.nome"""

        dados = self.db_manager.consultar_query(query)

        return dados
