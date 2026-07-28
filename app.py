from flask import Flask, request, g
import jwt 
from usuarios import login, listar_usuarios, buscar_usuario, remover_usuario, atualizar_usuario, atualizar_senha, buscar_usuario_por_email, usuario_para_json
from datetime import datetime, timedelta, UTC
from auth import SECRET_KEY, login_required

app = Flask(__name__)

@app.errorhandler(401)
def error_401(error):
    return {
        "erro": "Token inválido ou expirado"
    }, 401

print("APP NOVO SENDO EXECUTADO")

@app.route("/")
def home():
    return {
        "mensagem": "API Bancária do Lucas"
    }

@app.route("/login", methods=["POST"])
def login_api():
    dados = request.json

    email = dados["email"]
    senha = dados["senha"]

    resultado = login(email, senha)

    if resultado == "SUCESSO":
        token = jwt.encode(
            {"email": email,
            "exp": datetime.now(UTC) + timedelta(minutes=30)
            },
            SECRET_KEY,
            algorithm="HS256"
        )
        return{
            "resultado": resultado,
            "token": token
        }

    return {
        "resultado": resultado
    }

    
@app.route("/usuarios", methods=["GET"])
@login_required
def usuarios_api():
    

    usuarios = listar_usuarios()

    return {
        "usuarios": usuarios
    }

@app.route("/usuario/<id>", methods=["GET"])
@login_required
def usuario_api(id):


    usuario = buscar_usuario(id)

    return {
        "usuario": usuario 
    }

@app.route("/usuario/<id>", methods=["DELETE"])
@login_required
def remover_usuario_api(id):

    resultado = remover_usuario(id)

    return {
        "resultado": resultado
    }

@app.route("/usuario/<id>", methods=["PUT"])
@login_required
def atualizar_usuario_api(id):


    dados = request.json

    usuario = dados["usuario"]
    email = dados["email"]

    resultado = atualizar_usuario(id, usuario, email)

    return {
        "resultado": resultado
    }   
    

@app.route("/me", methods=["GET"])
@login_required
def meu_perfil():

    return usuario_para_json(g.usuario)
     

@app.route("/alterar_senha", methods=["PUT"])
@login_required
def alterar_senha_api():

    dados = request.json

    senha_atual = dados["senha_atual"]
    nova_senha = dados["nova_senha"]

    id_usuario = g.usuario[0]

    resultado = atualizar_senha(
    id_usuario,
    senha_atual,
    nova_senha
   )

    return {
        "resultado": resultado
    }


app.run(debug=True)

