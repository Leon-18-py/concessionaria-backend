from flask import Blueprint, jsonify, request

from app.services.cliente_service import ClienteService
from app.utils.auth import login_required

clientes_bp = Blueprint("clientes", __name__, url_prefix="/clientes")


@clientes_bp.post("")
@login_required
def cadastrar():
    cliente = ClienteService.cadastrar(request.get_json(silent=True) or {})
    return jsonify(cliente.to_dict()), 201


@clientes_bp.get("")
@login_required
def listar():
    return jsonify([c.to_dict() for c in ClienteService.listar()])


@clientes_bp.get("/<int:cliente_id>")
@login_required
def buscar(cliente_id):
    return jsonify(ClienteService.buscar(cliente_id).to_dict())


@clientes_bp.put("/<int:cliente_id>")
@login_required
def atualizar(cliente_id):
    cliente = ClienteService.atualizar(cliente_id, request.get_json(silent=True) or {})
    return jsonify(cliente.to_dict())


@clientes_bp.delete("/<int:cliente_id>")
@login_required
def remover(cliente_id):
    ClienteService.remover(cliente_id)
    return jsonify({"mensagem": "Cliente removido com sucesso."})
