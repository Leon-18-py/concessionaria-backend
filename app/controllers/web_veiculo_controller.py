from flask import Blueprint, redirect, render_template, request, url_for

from app.services.veiculo_service import VeiculoService
from app.utils.exceptions import ErroDeNegocio
from app.utils.web_auth import web_login_required

veiculos_web_bp = Blueprint("web_veiculos", __name__, url_prefix="/painel/veiculos")


@veiculos_web_bp.app_template_filter("real")
def formatar_real(valor):
    """35000 -> R$ 35.000,00"""
    try:
        numero = float(valor)
    except (TypeError, ValueError):
        return valor
    texto = f"{numero:,.2f}"
    return "R$ " + texto.replace(",", "X").replace(".", ",").replace("X", ".")


@veiculos_web_bp.get("")
@web_login_required
def listar():
    marca = request.args.get("marca", "").strip()
    modelo = request.args.get("modelo", "").strip()
    so_disponiveis = request.args.get("disponiveis") == "1"

    # busca por marca/modelo e filtro "somente disponíveis" usam a regra do service
    if marca or modelo or so_disponiveis:
        veiculos = VeiculoService.listar_disponiveis(marca or None, modelo or None)
    else:
        veiculos = VeiculoService.listar()

    filtros = {"marca": marca, "modelo": modelo, "disponiveis": so_disponiveis}
    return render_template("veiculos/lista.html", veiculos=veiculos, filtros=filtros)


@veiculos_web_bp.get("/novo")
@web_login_required
def novo_form():
    return render_template("veiculos/form_novo.html", veiculo={})


@veiculos_web_bp.post("/novo")
@web_login_required
def novo_salvar():
    dados = request.form.to_dict()
    try:
        VeiculoService.adicionar(dados)
    except ErroDeNegocio as erro:
        return (
            render_template("veiculos/form_novo.html", veiculo=dados, erro=erro.mensagem),
            erro.status_code,
        )
    return redirect(url_for("web_veiculos.listar", ok="Veículo cadastrado com sucesso."))


def _valores_do_veiculo(veiculo):
    return {
        "preco": f"{float(veiculo.preco):.2f}",
        "disponivel": "true" if veiculo.disponivel else "false",
    }


@veiculos_web_bp.get("/<placa>/editar")
@web_login_required
def editar_form(placa):
    try:
        veiculo = VeiculoService.buscar_por_placa(placa)
    except ErroDeNegocio as erro:
        return redirect(url_for("web_veiculos.listar", erro=erro.mensagem))
    return render_template(
        "veiculos/form_editar.html", veiculo=veiculo, valores=_valores_do_veiculo(veiculo)
    )


@veiculos_web_bp.post("/<placa>/editar")
@web_login_required
def editar_salvar(placa):
    try:
        veiculo = VeiculoService.buscar_por_placa(placa)
    except ErroDeNegocio as erro:
        return redirect(url_for("web_veiculos.listar", erro=erro.mensagem))

    valores = request.form.to_dict()
    dados = {
        "preco": valores.get("preco"),
        "disponivel": valores.get("disponivel") == "true",
    }
    try:
        VeiculoService.atualizar(placa, dados)
    except ErroDeNegocio as erro:
        return (
            render_template(
                "veiculos/form_editar.html", veiculo=veiculo, valores=valores, erro=erro.mensagem
            ),
            erro.status_code,
        )
    return redirect(url_for("web_veiculos.listar", ok="Veículo atualizado com sucesso."))


@veiculos_web_bp.post("/<placa>/remover")
@web_login_required
def remover(placa):
    try:
        VeiculoService.remover(placa)
    except ErroDeNegocio as erro:
        return redirect(url_for("web_veiculos.listar", erro=erro.mensagem))
    return redirect(url_for("web_veiculos.listar", ok="Veículo removido com sucesso."))
