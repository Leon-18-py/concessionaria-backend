from datetime import date

from flask import Blueprint, redirect, render_template, request, url_for

from app.services.cliente_service import ClienteService
from app.services.veiculo_service import VeiculoService
from app.services.venda_service import VendaService
from app.utils.exceptions import ErroDeNegocio
from app.utils.web_auth import web_login_required

vendas_web_bp = Blueprint("web_vendas", __name__, url_prefix="/painel/vendas")

# (valor gravado, texto exibido) — os valores precisam bater com FORMAS_PAGAMENTO do validators
FORMAS = [
    ("pix", "Pix"),
    ("dinheiro", "Dinheiro"),
    ("cartao_credito", "Cartão de crédito"),
    ("cartao_debito", "Cartão de débito"),
    ("financiamento", "Financiamento"),
    ("boleto", "Boleto"),
]
ROTULOS = dict(FORMAS)


@vendas_web_bp.app_template_filter("forma_pagamento")
def rotulo_forma_pagamento(valor):
    return ROTULOS.get(valor, valor)


@vendas_web_bp.get("")
@web_login_required
def listar():
    return render_template("vendas/lista.html", vendas=VendaService.listar())


def _render_form(valores, erro=None, status=200):
    """Monta o formulário com veículos disponíveis e clientes atuais."""
    pagina = render_template(
        "vendas/form.html",
        veiculos=VeiculoService.listar_disponiveis(),
        clientes=ClienteService.listar(),
        formas=FORMAS,
        valores=valores,
        erro=erro,
    )
    return pagina, status


@vendas_web_bp.get("/nova")
@web_login_required
def nova_form():
    return _render_form({"data_venda": date.today().isoformat()})


@vendas_web_bp.post("/nova")
@web_login_required
def nova_salvar():
    valores = request.form.to_dict()
    dados = {
        "placa": valores.get("placa"),
        "cliente_id": valores.get("cliente_id"),
        "forma_pagamento": valores.get("forma_pagamento"),
        # campos vazios usam o padrão do service (preço de tabela / data de hoje)
        "valor_venda": valores.get("valor_venda") or None,
        "data_venda": valores.get("data_venda") or None,
    }
    try:
        VendaService.realizar(dados)
    except ErroDeNegocio as erro:
        return _render_form(valores, erro=erro.mensagem, status=erro.status_code)
    return redirect(url_for("web_vendas.listar", ok="Venda registrada com sucesso."))
