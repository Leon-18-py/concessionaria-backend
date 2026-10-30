from app.extensions import db
from app.models import Cliente
from app.repositories.base_repository import BaseRepository


class ClienteRepository(BaseRepository):
    @staticmethod
    def adicionar(cliente):
        db.session.add(cliente)

    @staticmethod
    def remover(cliente):
        db.session.delete(cliente)

    @staticmethod
    def listar():
        return db.session.execute(db.select(Cliente).order_by(Cliente.id)).scalars().all()

    @staticmethod
    def buscar_por_id(cliente_id):
        return db.session.get(Cliente, cliente_id)

    @staticmethod
    def buscar_por_email(email):
        return db.session.execute(db.select(Cliente).filter_by(email=email)).scalar_one_or_none()

    @staticmethod
    def buscar_por_telefone(telefone):
        return db.session.execute(
            db.select(Cliente).filter_by(telefone=telefone)
        ).scalar_one_or_none()
