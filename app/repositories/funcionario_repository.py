from app.extensions import db
from app.models import Funcionario
from app.repositories.base_repository import BaseRepository


class FuncionarioRepository(BaseRepository):
    @staticmethod
    def adicionar(funcionario):
        db.session.add(funcionario)

    @staticmethod
    def buscar_por_login(login):
        return db.session.execute(
            db.select(Funcionario).filter_by(login=login)
        ).scalar_one_or_none()

    @staticmethod
    def buscar_por_id(funcionario_id):
        return db.session.get(Funcionario, funcionario_id)
