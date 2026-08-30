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

class TelefonesDAO:
    def __init__(self, db_manager):
        self.db_manager = db_manager

    def get_by_aluno_id(self, id_aluno):
        return []

    def att_telefones(self, id_aluno, novos, removidos):
        def transacao(cursor):
            # adicionar novos
            for telefone in novos:
                query_tel = """
                    INSERT INTO telefone
                    (numero, prioridade)
                    VALUES (%s, %s);
                """

                cursor.execute(
                    query_tel,
                    (telefone['numero'],
                     telefone['prioridade'])
                )
            id_telefone = cursor.lastrowid

            query_aluno_tel = """
                INSERT INTO aluno_telefone
                (id_aluno, id_telefone)
                VALUES (%s, %s);
            """
            cursor.execute(
                query_aluno_tel
                (id_aluno, id_telefone)
            )

            # remover antigos

            for id_telefone in removidos:
                query_del = """
                    DELETE FROM telefone
                    WHERE id_telefone = %s
                """

                cursor.execute(
                    query_del,
                    (id_telefone,)
                )
        return self.db_manager.executar_funcao(transacao)

    def delete_telefone(self, id_telefone):

        query_tel = """
            DELETE t, att
            FROM telefone t
            JOIN aluno_telefone att
            ON t.id_telefone = att.id_telefone
            WHERE t.id_telefone = %s;
        """
        self.db_manager.executar_query(
            query_tel,
            (id_telefone,)
        )
