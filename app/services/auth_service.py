from flask import current_app
from itsdangerous import BadSignature, SignatureExpired, URLSafeTimedSerializer
from werkzeug.security import check_password_hash, generate_password_hash

from app.models import Funcionario
from app.repositories.funcionario_repository import FuncionarioRepository
from app.utils.exceptions import ConflitoErro, NaoAutorizadoErro
from app.utils.validators import validar_texto_obrigatorio


class AuthService:
    SALT = "concessionaria-auth"

    @staticmethod
    def _serializer():
        return URLSafeTimedSerializer(current_app.config["SECRET_KEY"], salt=AuthService.SALT)

    @staticmethod
    def criar_funcionario(login, senha):
        login = validar_texto_obrigatorio(login, "login")
        senha = validar_texto_obrigatorio(senha, "senha")
        if FuncionarioRepository.buscar_por_login(login):
            raise ConflitoErro("Login já cadastrado.")
        funcionario = Funcionario(login=login, senha_hash=generate_password_hash(senha))
        FuncionarioRepository.adicionar(funcionario)
        FuncionarioRepository.commit()
        return funcionario

    @staticmethod
    def login(login, senha):
        funcionario = FuncionarioRepository.buscar_por_login(str(login or ""))
        if not funcionario or not check_password_hash(funcionario.senha_hash, str(senha or "")):
            raise NaoAutorizadoErro("Login ou senha inválidos.")
        return AuthService._serializer().dumps({"id": funcionario.id})

    @staticmethod
    def validar_token(token):
        try:
            dados = AuthService._serializer().loads(
                token, max_age=current_app.config["TOKEN_MAX_AGE"]
            )
        except SignatureExpired:
            raise NaoAutorizadoErro("Token expirado. Faça login novamente.")
        except BadSignature:
            raise NaoAutorizadoErro("Token inválido.")
        funcionario = FuncionarioRepository.buscar_por_id(dados.get("id"))
        if not funcionario:
            raise NaoAutorizadoErro("Funcionário não encontrado.")
        return funcionario
