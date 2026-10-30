import click
from flask import Flask, jsonify

from config import Config
from app.extensions import db
from app.utils.exceptions import ErroDeNegocio


def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    db.init_app(app)

    # importa os models para o SQLAlchemy conhecer as tabelas
    from app import models  # noqa: F401

    from app.controllers.auth_controller import auth_bp
    from app.controllers.cliente_controller import clientes_bp
    from app.controllers.veiculo_controller import veiculos_bp
    from app.controllers.venda_controller import vendas_bp
    from app.controllers.web_controller import web_bp
    from app.controllers.web_cliente_controller import clientes_web_bp
    from app.controllers.web_veiculo_controller import veiculos_web_bp
    from app.controllers.web_venda_controller import vendas_web_bp

    app.register_blueprint(auth_bp)
    app.register_blueprint(clientes_bp)
    app.register_blueprint(veiculos_bp)
    app.register_blueprint(vendas_bp)
    app.register_blueprint(web_bp)
    app.register_blueprint(clientes_web_bp)
    app.register_blueprint(veiculos_web_bp)
    app.register_blueprint(vendas_web_bp)

    @app.errorhandler(ErroDeNegocio)
    def tratar_erro_negocio(erro):
        return jsonify({"erro": erro.mensagem}), erro.status_code

    @app.errorhandler(404)
    def rota_nao_encontrada(_):
        return jsonify({"erro": "Rota não encontrada."}), 404

    @app.errorhandler(405)
    def metodo_nao_permitido(_):
        return jsonify({"erro": "Método não permitido."}), 405

    with app.app_context():
        db.create_all()

    @app.cli.command("criar-funcionario")
    @click.argument("login")
    @click.argument("senha")
    def criar_funcionario(login, senha):
        """Cria um funcionário: flask criar-funcionario LOGIN SENHA"""
        from app.services.auth_service import AuthService

        AuthService.criar_funcionario(login, senha)
        click.echo(f"Funcionário '{login}' criado com sucesso.")

    return app
