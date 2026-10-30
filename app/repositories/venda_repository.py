from app.extensions import db
from app.models import Venda
from app.repositories.base_repository import BaseRepository


class VendaRepository(BaseRepository):
    @staticmethod
    def adicionar(venda):
        db.session.add(venda)

    @staticmethod
    def listar():
        return db.session.execute(db.select(Venda).order_by(Venda.id)).scalars().all()

    @staticmethod
    def existe_para_cliente(cliente_id):
        return (
            db.session.execute(db.select(Venda.id).filter_by(cliente_id=cliente_id).limit(1))
            .first()
            is not None
        )

    @staticmethod
    def existe_para_veiculo(veiculo_id):
        return (
            db.session.execute(db.select(Venda.id).filter_by(veiculo_id=veiculo_id).limit(1))
            .first()
            is not None
        )
