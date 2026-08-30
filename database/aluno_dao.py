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

    def delete_aluno(self, id_aluno):
        query_del_tel = """
            DELETE FROM telefone
            WHERE id_telefone IN (
                SELECT id_telefone
                FROM aluno_telefone
                WHERE id_aluno = %s
            )
        """

        query_del_endereco = """
                    DELETE FROM endereco
                    WHERE id_endereco IN (
                        SELECT id_endereco
                        FROM aluno
                        WHERE id_aluno = %s
                    )
                """

        query_del_aluno = """
            DELETE FROM aluno
            WHERE id_aluno = %s
        """
        queries = [
            query_del_tel,
            query_del_endereco,
            query_del_aluno
        ]

        valores = [
            (id_aluno,),
            (id_aluno,),
            (id_aluno,)
        ]

        return self.db_manager.executar_transacao(
            queries,
            valores
        )

    def add_aluno(self, aluno):

        def transacao(cursor):
            nome = aluno['nome']
            cpf = aluno['cpf']
            email = aluno['email']
            data_nasc = aluno['data_nasc']
            status_matricula = 'Ativa'
            curso = aluno['curso']
            cep = aluno['cep']
            estado = aluno['estado']
            cidade = aluno['cidade']
            bairro = aluno['bairro']
            logradouro = aluno['logradouro']
            numero = aluno['numero']

            query_endereco = """
                INSERT INTO endereco(
                cep, estado, cidade, bairro, logradouro, numero
                )
                VALUES (%s, %s, %s, %s, %s, %s);
                """
            dados_endereco = (
                cep,
                estado,
                cidade,
                bairro,
                logradouro,
                numero
            )

            cursor.execute(query_endereco, dados_endereco)

            id_endereco = cursor.lastrowid
            print(
                f"endereco:{id_endereco} cadastrado. dados: {dados_endereco}")
            query_aluno = """
                            INSERT INTO aluno (
                            nome, cpf, email, data_nasc, status_matricula, id_curso, id_endereco
                            )
                            VALUES (%s, %s, %s, %s, %s, %s, %s);
                            """

            dados_aluno = (
                nome, cpf, email, data_nasc, status_matricula, curso, id_endereco
            )

            cursor.execute(query_aluno, dados_aluno)
            id_aluno = cursor.lastrowid

            print(f"aluno:{id_aluno} cadastrado. dados: {dados_aluno}")

            for telefone in aluno['telefones']:

                numero_tel = telefone['numero']
                prioridade = telefone['prioridade']
                if prioridade == "Principal":
                    prioridade = 1
                elif prioridade == "Secundário":
                    prioridade = 2
                elif prioridade == "Emergência":
                    prioridade = 0
                query_telefone = """
                    INSERT INTO telefone(
                    numero, prioridade
                    )
                    VALUES (%s, %s);
                    """
                dados_tel = (numero_tel, prioridade)

                cursor.execute(query_telefone, dados_tel)

                id_telefone = cursor.lastrowid

                query_telefone_aluno = """
                    INSERT INTO aluno_telefone(
                    id_aluno, id_telefone
                    )
                    VALUES (%s, %s);
                    """
                dados_tel_aluno = (id_aluno, id_telefone)

                cursor.execute(query_telefone_aluno, dados_tel_aluno)
                print(
                    f"telefone:{id_telefone} cadastrado. dados: {dados_tel_aluno}")

            return id_aluno

        print(aluno)
        return self.db_manager.executar_funcao(transacao)

    def load_data_aluno(self, id_aluno):

        query_aluno = """
                        SELECT nome, data_nasc, cpf, email, id_endereco, id_curso
                        FROM aluno
                        WHERE id_aluno = %s
                """
        resultado_aluno = self.db_manager.consultar_query(
            query_aluno,
            (id_aluno,)
        )[0]
        id_endereco = resultado_aluno['id_endereco']

        query_endereco = """
                        SELECT cep, estado, cidade, bairro, logradouro, numero
                        FROM endereco
                        WHERE id_endereco =%s
                """

        resultado_endereco = self.db_manager.consultar_query(
            query_endereco,
            (id_endereco,)
        )[0]

        query_telefone_aluno = """
                    SELECT id_telefone, numero, prioridade
                    FROM telefone
                    WHERE id_telefone IN (
                        SELECT id_telefone
                        FROM aluno_telefone
                        WHERE id_aluno = %s
                    )
                """
        resultado_telefone_aluno = self.db_manager.consultar_query(
            query_telefone_aluno,
            (id_aluno,)
        )
        resultado_aluno["id_aluno"] = id_aluno

        return resultado_aluno, resultado_endereco, resultado_telefone_aluno

    def att_aluno(self, dados, novos, removidos):
        def transacao(cursor):
            # Aluno
            query_alu = """
                UPDATE aluno
                SET nome = %s,
                    cpf = %s,
                    email = %s,
                    data_nasc = %s,
                    id_curso = %s
                WHERE id_aluno = %s
            """

            cursor.execute(
                query_alu,
                (
                    dados['nome'],
                    dados['cpf'],
                    dados['email'],
                    dados['data_nasc'],
                    dados['curso'],
                    dados['id_aluno']
                )
            )
            query_end = """
                UPDATE endereco
                SET cep = %s,
                    estado = %s,
                    cidade = %s,
                    bairro = %s,
                    logradouro = %s,
                    numero = %s
                WHERE id_endereco = %s
            """
            cursor.execute(
                query_end,
                (dados['cep'],
                 dados['estado'],
                 dados['cidade'],
                 dados['bairro'],
                 dados['logradouro'],
                 dados['numero'],
                 dados['id_endereco'])
            )

            # Telefones
            # adicionar novos

            query_tel = """
                    INSERT INTO telefone
                    (numero, prioridade)
                    VALUES (%s, %s);
                """
            query_aluno_tel = """
                    INSERT INTO aluno_telefone
                    (id_aluno, id_telefone)
                    VALUES (%s, %s);
                """

            for telefone in novos:
                cursor.execute(
                    query_tel,
                    (telefone['numero'],
                        telefone['prioridade'])
                )
                id_telefone = cursor.lastrowid

                cursor.execute(
                    query_aluno_tel,
                    (dados['id_aluno'], id_telefone)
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
            return True
        return self.db_manager.executar_funcao(transacao)
