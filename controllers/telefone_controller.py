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

from models.telefones_table_model import TelefonesTableModel
from database.telefones_dao import TelefonesDAO


class TelefoneController:
    def __init__(self, db_manager):
        self.telefones_dao = TelefonesDAO(db_manager)
        self.model = TelefonesTableModel([])

    def telefones_model_load(self, aluno_id):
        dados = self.telefones_dao.get_by_aluno_id(aluno_id)

        self.model.att_data(dados)

        return self.model

    def add_telefone(self, aluno_id, telefones):

        prioridades = {
            "Emergência": 1,
            "Principal": 2,
            "Secundário": 3
        }

        dados = []
        for telefone in telefones:
            dados.append({
                "numero": telefone['numero'],
                "prioridade": prioridades[telefone['prioridade']]
            })

        return self.telefones_dao.add_telefone(
            aluno_id,
            telefones
        )

    def delete_telefone(self, id_telefone):
        return self.telefones_dao.delete_telefone(
            id_telefone
        )
