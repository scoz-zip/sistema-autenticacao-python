from flask import request, abort, g

from functools import wraps

import jwt
from jwt import ExpiredSignatureError, InvalidTokenError

from usuarios import buscar_usuario_por_email

import os
from dotenv import load_dotenv

load_dotenv()

SECRET_KEY = os.getenv("SECRET_KEY")

def login_required(func):
    @wraps(func)
    def wrapper(*args, **kwargs):

        validar_token()

        return func(*args, **kwargs)

    return wrapper


def validar_token():

    token = request.headers.get("Authorization")

    if not token:
        abort(401)

    token = token.replace("Bearer ", "")

    try:
        dados = jwt.decode(
            token,
            SECRET_KEY,
            algorithms=["HS256"]
        )

        email = dados["email"]
        usuario = buscar_usuario_por_email(email)

        g.usuario = usuario

        return usuario

    except ExpiredSignatureError:
        abort(401)

    except InvalidTokenError:
        abort(401)