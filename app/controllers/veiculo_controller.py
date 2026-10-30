from flask import Blueprint, jsonify, request

from app.services.veiculo_service import VeiculoService
from app.utils.auth import login_required

veiculos_bp = Blueprint("veiculos", __name__, url_prefix="/veiculos")


@veiculos_bp.post("")
@login_required
def adicionar():
    veiculo = VeiculoService.adicionar(request.get_json(silent=True) or {})
    return jsonify(veiculo.to_dict()), 201


@veiculos_bp.get("")
@login_required
def listar():
    return jsonify([v.to_dict() for v in VeiculoService.listar()])


@veiculos_bp.get("/disponiveis")
@login_required
def listar_disponiveis():
    veiculos = VeiculoService.listar_disponiveis(
        marca=request.args.get("marca"), modelo=request.args.get("modelo")
    )
    return jsonify([v.to_dict() for v in veiculos])


@veiculos_bp.get("/<placa>")
@login_required
def buscar(placa):
    return jsonify(VeiculoService.buscar_por_placa(placa).to_dict())


@veiculos_bp.patch("/<placa>")
@login_required
def atualizar(placa):
    veiculo = VeiculoService.atualizar(placa, request.get_json(silent=True) or {})
    return jsonify(veiculo.to_dict())


@veiculos_bp.delete("/<placa>")
@login_required
def remover(placa):
    VeiculoService.remover(placa)
    return jsonify({"mensagem": "Veículo removido com sucesso."})
