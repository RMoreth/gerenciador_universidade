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
from utils.normalizer import Normalizer


class AlunoController:
    def __init__(self, db_manager):
        self.aluno_dao = AlunoDAO(db_manager)
        self.model = AlunoTableModel([])

    def alunos_model_load(self):
        dados = self.aluno_dao.get_all()

        self.model.att_data(dados)

        return self.model

    def delete_aluno(self, id_aluno):
        resultado = self.aluno_dao.delete_aluno(id_aluno)

        if resultado:
            self.alunos_model_load()

        return resultado

    def add_aluno(self, dados):
        dados['cpf'] = Normalizer.to_digit(dados['cpf'])
        dados['cep'] = Normalizer.to_digit(dados['cep'])
        dados['data_nasc'] = Normalizer.data(dados['data_nasc'])

        for telefone in dados['telefones']:
            telefone['numero'] = Normalizer.to_digit(telefone['numero'])

        return self.aluno_dao.add_aluno(dados)

    def get_aluno(self, id_aluno):
        return self.aluno_dao.load_data_aluno(id_aluno)

    def att_aluno(self, dados, novos, removidos):
        print(f"dados: {dados}")
        dados['cpf'] = Normalizer.to_digit(dados['cpf'])
        dados['cep'] = Normalizer.to_digit(dados['cep'])
        dados['data_nasc'] = Normalizer.data(dados['data_nasc'])
        novos = Normalizer.prioridade(novos)

        for telefone in novos:
            telefone['numero'] = Normalizer.to_digit(telefone['numero'])

        return self.aluno_dao.att_aluno(dados, novos, removidos)
