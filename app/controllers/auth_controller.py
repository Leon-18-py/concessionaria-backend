from flask import Blueprint, jsonify, request

from app.services.auth_service import AuthService

auth_bp = Blueprint("auth", __name__, url_prefix="/auth")


@auth_bp.post("/login")
def login():
    dados = request.get_json(silent=True) or {}
    token = AuthService.login(dados.get("login"), dados.get("senha"))
    return jsonify({"token": token})
