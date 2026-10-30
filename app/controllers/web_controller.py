from flask import Blueprint, current_app, redirect, render_template, request, url_for

from app.services.auth_service import AuthService
from app.services.cliente_service import ClienteService
from app.services.veiculo_service import VeiculoService
from app.services.venda_service import VendaService
from app.utils.exceptions import ErroDeNegocio
from app.utils.web_auth import COOKIE_TOKEN, web_login_required

# Páginas HTML (Jinja). As rotas JSON continuam nos outros blueprints.
web_bp = Blueprint("web", __name__)


@web_bp.get("/")
def inicio():
    return redirect(url_for("web.painel"))


@web_bp.get("/login")
def login():
    return render_template("login.html", erro=request.args.get("erro"))


@web_bp.post("/login")
def login_post():
    try:
        token = AuthService.login(request.form.get("login"), request.form.get("senha"))
    except ErroDeNegocio as erro:
        return render_template("login.html", erro=erro.mensagem), erro.status_code

    resposta = redirect(url_for("web.painel"))
    resposta.set_cookie(
        COOKIE_TOKEN,
        token,
        max_age=current_app.config["TOKEN_MAX_AGE"],
        httponly=True,  # JavaScript não consegue ler o cookie
        samesite="Lax",  # não é enviado em requisições de outros sites
    )
    return resposta


@web_bp.get("/logout")
def logout():
    resposta = redirect(url_for("web.login"))
    resposta.delete_cookie(COOKIE_TOKEN)
    return resposta


@web_bp.get("/painel")
@web_login_required
def painel():
    resumo = {
        "clientes": len(ClienteService.listar()),
        "disponiveis": len(VeiculoService.listar_disponiveis()),
        "vendas": len(VendaService.listar()),
    }
    return render_template("painel.html", resumo=resumo)
