from flask import Blueprint, jsonify, request

from app.services.venda_service import VendaService
from app.utils.auth import login_required

vendas_bp = Blueprint("vendas", __name__, url_prefix="/vendas")


@vendas_bp.post("")
@login_required
def realizar():
    venda = VendaService.realizar(request.get_json(silent=True) or {})
    return jsonify(venda.to_dict()), 201


@vendas_bp.get("")
@login_required
def listar():
    return jsonify([v.to_dict() for v in VendaService.listar()])
