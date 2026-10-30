import re
from datetime import date, datetime

from app.utils.exceptions import ValidacaoErro

EMAIL_REGEX = re.compile(r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+(\.[A-Za-z0-9-]+)*\.[A-Za-z]{2,}$")

FORMAS_PAGAMENTO = {
    "dinheiro",
    "pix",
    "cartao_credito",
    "cartao_debito",
    "financiamento",
    "boleto",
}


def validar_email(email):
    if not isinstance(email, str) or not EMAIL_REGEX.match(email.strip()):
        raise ValidacaoErro("E-mail inválido: informe um formato como nome@dominio.com.")
    return email.strip().lower()


def validar_telefone(telefone):
    digitos = re.sub(r"\D", "", str(telefone or ""))
    if len(digitos) not in (10, 11):
        raise ValidacaoErro("Telefone inválido: informe DDD + número (10 ou 11 dígitos).")
    return digitos


def validar_texto_obrigatorio(valor, campo):
    if not isinstance(valor, str) or not valor.strip():
        raise ValidacaoErro(f"O campo '{campo}' é obrigatório.")
    return valor.strip()


def validar_numero_positivo(valor, campo):
    try:
        numero = float(valor)
    except (TypeError, ValueError):
        raise ValidacaoErro(f"O campo '{campo}' deve ser numérico.")
    if numero <= 0:
        raise ValidacaoErro(f"O campo '{campo}' deve ser maior que zero.")
    return numero


def validar_ano(ano):
    try:
        ano = int(ano)
    except (TypeError, ValueError):
        raise ValidacaoErro("O campo 'ano' deve ser um número inteiro.")
    if ano < 1900 or ano > date.today().year + 1:
        raise ValidacaoErro("Ano do veículo inválido.")
    return ano


def validar_forma_pagamento(forma):
    forma = validar_texto_obrigatorio(forma, "forma_pagamento").lower()
    if forma not in FORMAS_PAGAMENTO:
        raise ValidacaoErro(
            "Forma de pagamento inválida. Use: " + ", ".join(sorted(FORMAS_PAGAMENTO)) + "."
        )
    return forma


def validar_data(valor):
    if valor is None:
        return date.today()
    try:
        return datetime.strptime(str(valor), "%Y-%m-%d").date()
    except ValueError:
        raise ValidacaoErro("Data inválida: use o formato AAAA-MM-DD.")
