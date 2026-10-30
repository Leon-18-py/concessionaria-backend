from app.extensions import db
from app.models import Veiculo
from app.repositories.base_repository import BaseRepository


class VeiculoRepository(BaseRepository):
    @staticmethod
    def adicionar(veiculo):
        db.session.add(veiculo)

    @staticmethod
    def remover(veiculo):
        db.session.delete(veiculo)

    @staticmethod
    def listar():
        return db.session.execute(db.select(Veiculo).order_by(Veiculo.id)).scalars().all()

    @staticmethod
    def listar_disponiveis():
        return (
            db.session.execute(
                db.select(Veiculo).filter_by(disponivel=True).order_by(Veiculo.id)
            )
            .scalars()
            .all()
        )

    @staticmethod
    def buscar_por_placa(placa, bloquear=False):
        consulta = db.select(Veiculo).filter_by(placa=placa)
        if bloquear:
            consulta = consulta.with_for_update()
        return db.session.execute(consulta).scalar_one_or_none()

    @staticmethod
    def buscar_disponiveis(marca=None, modelo=None):
        consulta = db.select(Veiculo).filter_by(disponivel=True)
        if marca:
            consulta = consulta.where(Veiculo.marca.ilike(f"%{marca}%"))
        if modelo:
            consulta = consulta.where(Veiculo.modelo.ilike(f"%{modelo}%"))
        return db.session.execute(consulta.order_by(Veiculo.id)).scalars().all()
