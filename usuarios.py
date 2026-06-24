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
            return
            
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
