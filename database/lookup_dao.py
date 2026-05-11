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

class LookupDAO:
    def __init__(self, db_manager):
        self.db_manager = db_manager

    def get_curso_names(self):

        query = "SELECT nome FROM curso ORDER BY nome"

        dados = self.db_manager.consultar_query(query)

        return [curso['nome'] for curso in dados]

    def get_departamento_names(self):

        query = "SELECT nome FROM departamento ORDER BY nome"

        dados = self.db_manager.consultar_query(query)

        departamentos = []

        for dado in dados:
            nome = dado['nome']
            nome = nome.removeprefix("Departamento de").strip()
            departamentos.append(nome)

        return departamentos
