import re

from flask import Blueprint, redirect, render_template, request, url_for

from app.services.cliente_service import ClienteService
from app.utils.exceptions import ErroDeNegocio
from app.utils.web_auth import web_login_required

clientes_web_bp = Blueprint("web_clientes", __name__, url_prefix="/painel/clientes")


@clientes_web_bp.app_template_filter("telefone")
def formatar_telefone(valor):
    """Mostra 88999991234 como (88) 99999-1234; se não for válido, devolve como veio."""
    digitos = re.sub(r"\D", "", str(valor or ""))
    if len(digitos) == 11:
        return f"({digitos[:2]}) {digitos[2:7]}-{digitos[7:]}"
    if len(digitos) == 10:
        return f"({digitos[:2]}) {digitos[2:6]}-{digitos[6:]}"
    return valor or ""


@clientes_web_bp.get("")
@web_login_required
def listar():
    return render_template("clientes/lista.html", clientes=ClienteService.listar())


@clientes_web_bp.get("/novo")
@web_login_required
def novo_form():
    return render_template(
        "clientes/form.html",
        titulo="Novo cliente",
        acao=url_for("web_clientes.novo_salvar"),
        cliente={},
    )


@clientes_web_bp.post("/novo")
@web_login_required
def novo_salvar():
    dados = request.form.to_dict()
    try:
        ClienteService.cadastrar(dados)
    except ErroDeNegocio as erro:
        # reexibe o formulário com o que foi digitado e a mensagem de erro
        return (
            render_template(
                "clientes/form.html",
                titulo="Novo cliente",
                acao=url_for("web_clientes.novo_salvar"),
                cliente=dados,
                erro=erro.mensagem,
            ),
            erro.status_code,
        )
    return redirect(url_for("web_clientes.listar", ok="Cliente cadastrado com sucesso."))


@clientes_web_bp.get("/<int:cliente_id>/editar")
@web_login_required
def editar_form(cliente_id):
    try:
        cliente = ClienteService.buscar(cliente_id)
    except ErroDeNegocio as erro:
        return redirect(url_for("web_clientes.listar", erro=erro.mensagem))
    return render_template(
        "clientes/form.html",
        titulo=f"Editar cliente #{cliente.id}",
        acao=url_for("web_clientes.editar_salvar", cliente_id=cliente.id),
        cliente=cliente,
    )


@clientes_web_bp.post("/<int:cliente_id>/editar")
@web_login_required
def editar_salvar(cliente_id):
    dados = request.form.to_dict()
    try:
        ClienteService.atualizar(cliente_id, dados)
    except ErroDeNegocio as erro:
        return (
            render_template(
                "clientes/form.html",
                titulo=f"Editar cliente #{cliente_id}",
                acao=url_for("web_clientes.editar_salvar", cliente_id=cliente_id),
                cliente=dados,
                erro=erro.mensagem,
            ),
            erro.status_code,
        )
    return redirect(url_for("web_clientes.listar", ok="Cliente atualizado com sucesso."))


@clientes_web_bp.post("/<int:cliente_id>/remover")
@web_login_required
def remover(cliente_id):
    try:
        ClienteService.remover(cliente_id)
    except ErroDeNegocio as erro:
        return redirect(url_for("web_clientes.listar", erro=erro.mensagem))
    return redirect(url_for("web_clientes.listar", ok="Cliente removido com sucesso."))
