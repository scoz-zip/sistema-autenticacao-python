from database import conectar
import bcrypt

def cadastrar_usuario(usuario, email, senha):
    conexao = conectar()
    cursor = conexao.cursor()
    sql_verifica = """
    SELECT * FROM usuarios
    WHERE usuario = %s
    """
    cursor.execute(sql_verifica, (usuario,))

    resultado = cursor.fetchone()

    if resultado:
        print("Usuário já existe!")

        cursor.close()
        conexao.close()
        return

    sql_verifica_email = """
    SELECT * FROM usuarios
    WHERE email = %s
    """
    cursor.execute(sql_verifica_email, (email,))
    
    resultado = cursor.fetchone()

    if resultado:
        print("E-mail já cadastrado!")

        cursor.close()
        conexao.close()
        return

    sql = """
    INSERT INTO usuarios (usuario, email, senha)
    VALUES (%s, %s, %s)
    """
    senha_hash = bcrypt.hashpw(
        senha.encode('utf-8'),
        bcrypt.gensalt()
    ).decode('utf-8') 


    cursor.execute(sql, (usuario, email, senha_hash))

    conexao.commit()

    print("Usuário cadastrado com sucesso!")

    cursor.close()
    conexao.close()

def login(email, senha):

        conexao = conectar()
        cursor = conexao.cursor()

        sql = """
        SELECT * FROM usuarios
        WHERE email = %s
        """

        cursor.execute(sql, (email,))

        resultado = cursor.fetchone()

        if resultado and resultado[4] >= 3:
            print("Conta bloqueada por excesso de tentativas!")

            sql_log_bloqueado = """
            INSERT INTO logs_login (
            email,
            data_hora,
            resultado
            )
            VALUES (
                %s,
                NOW(),
                'BLOQUEADO'
            )
            """
            cursor.execute(sql_log_bloqueado, (email,))
            conexao.commit()

            cursor.close()
            conexao.close()
            return "BLOQUEADO"
            
        if resultado:

            hash_salvo = resultado[2]

            if bcrypt.checkpw(
                senha.encode("utf-8"),
                hash_salvo.encode("utf-8")  
            ):
                sql_reset = """
                UPDATE usuarios
                SET tentativas = 0
                WHERE email = %s
                """
                cursor.execute(sql_reset, (email,))
                conexao.commit()

                sql_log_sucesso = """
                INSERT INTO logs_login (
                email,
                data_hora,
                resultado
                )
                VALUES (
                    %s,
                    NOW(),
                    'SUCESSO'
                )
                """

                cursor.execute(sql_log_sucesso, (email,))
                conexao.commit()

                print(f"Bem-vindo, {resultado[1]}!")
                return "SUCESSO"
            else:
                sql_tentativas = """
                UPDATE usuarios
                SET tentativas = tentativas + 1
                WHERE email = %s
                """

                sql_log = """
                INSERT INTO logs_login (
                email,
                data_hora,
                resultado
                )
                VALUES (
                    %s,
                    NOW(),
                    'FALHA'
                )
                """

                cursor.execute(sql_tentativas, (email,))
                conexao.commit()

                cursor.execute(sql_log, (email,))
                conexao.commit()


                sql_busca = """
                SELECT tentativas FROM usuarios
                WHERE email = %s
                """

                cursor.execute(sql_busca, (email,))
                tentativas = cursor.fetchone()[0]

                if tentativas >= 3:
                    print("Conta bloqueada por excesso de tentativas!")
                else:
                    print("Usuário ou senha incorretos!")
        else:
            print("Usuário ou senha incorretos!")
            return "FALHA"

def listar_usuarios():

    conexao = conectar()
    cursor = conexao.cursor()

    sql = """
    SELECT usuario, email
    FROM usuarios
    """

    cursor.execute(sql)
    
    usuarios = cursor.fetchall()

    cursor.close()
    conexao.close()

    return usuarios

def buscar_usuario(id):

    conexao = conectar()
    cursor = conexao.cursor()

    sql = """
    SELECT usuario, email
    FROM usuarios
    WHERE id = %s
    """

    cursor.execute(sql, (id,))
    usuario = cursor.fetchone()

    cursor.close()
    conexao.close()

    return usuario

def buscar_usuario_por_email(email):

    conexao = conectar()
    cursor = conexao.cursor()

    sql = """
    SELECT *
    FROM usuarios
    WHERE email = %s
    """

    cursor.execute(sql, (email,))
    resultado = cursor.fetchone()

    cursor.close()
    conexao.close()

    return resultado

def remover_usuario(id):

    conexao = conectar()
    cursor = conexao.cursor()

    sql = """
    DELETE FROM usuarios
    WHERE id = %s
    """

    cursor.execute(sql, (id,))
    conexao.commit()

    cursor.close()
    conexao.close()

    return "Usuário removido com sucesso!"

def atualizar_usuario(id, usuario, email):

    conexao = conectar()
    cursor = conexao.cursor()

    sql = """
    UPDATE usuarios
    SET usuario = %s,
        email = %s
    WHERE id = %s
    """
    cursor.execute(sql, (usuario, email, id))
    conexao.commit()

    cursor.close()
    conexao.close()

    return "USUÁRIO_ATUALIZADO"

def usuario_para_json(usuario):
    return {
        "id": usuario[0],
        "usuario": usuario[1],
        "email": usuario[3]
    }

def atualizar_senha(id_usuario, senha_atual, nova_senha):

    conexao = conectar()
    cursor = conexao.cursor()

    sql = """
    SELECT senha
    FROM usuarios
    WHERE id = %s
    """

    cursor.execute(sql, (id_usuario,))
    resultado = cursor.fetchone()

    if not resultado:
        cursor.close()
        conexao.close()
        return "USUARIO_NAO_ENCONTRADO"

    hash_salvo = resultado[0]

    if not bcrypt.checkpw(
        senha_atual.encode("utf-8"),
        hash_salvo.encode("utf-8")
    ):
        cursor.close()
        conexao.close()
        return "SENHA_INCORRETA"

    nova_senha_hash = bcrypt.hashpw(
        nova_senha.encode("utf-8"),
        bcrypt.gensalt()
    )

    sql_atualiza = """
    UPDATE usuarios
    SET senha = %s
    WHERE id = %s
    """
    cursor.execute(sql_atualiza, (nova_senha_hash.decode("utf-8"), id_usuario))
    conexao.commit()
    cursor.close()
    conexao.close()

    return "SENHA_ATUALIZADA"
