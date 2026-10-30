from functools import wraps

from flask import g, redirect, request, url_for

from app.services.auth_service import AuthService
from app.utils.exceptions import ErroDeNegocio

COOKIE_TOKEN = "token"


def web_login_required(funcao):

    @wraps(funcao)
    def wrapper(*args, **kwargs):
        token = request.cookies.get(COOKIE_TOKEN)
        if not token:
            return redirect(url_for("web.login"))
        try:
            g.funcionario = AuthService.validar_token(token)
        except ErroDeNegocio:
            resposta = redirect(url_for("web.login", erro="Login expirado. Entre novamente."))
            resposta.delete_cookie(COOKIE_TOKEN)
            return resposta
        return funcao(*args, **kwargs)

    return wrapper
