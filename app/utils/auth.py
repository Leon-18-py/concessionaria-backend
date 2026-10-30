from functools import wraps

from flask import g, request

from app.services.auth_service import AuthService
from app.utils.exceptions import NaoAutorizadoErro


def login_required(funcao):

    @wraps(funcao)
    def wrapper(*args, **kwargs):
        cabecalho = request.headers.get("Authorization", "")
        partes = cabecalho.split()
        if len(partes) != 2 or partes[0].lower() != "bearer":
            raise NaoAutorizadoErro("Autenticação necessária: envie 'Authorization: Bearer <token>'.")
        g.funcionario = AuthService.validar_token(partes[1])
        return funcao(*args, **kwargs)

    return wrapper
