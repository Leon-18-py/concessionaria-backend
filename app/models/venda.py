from app.extensions import db


class Venda(db.Model):
    __tablename__ = "vendas"

    id = db.Column(db.Integer, primary_key=True)
    veiculo_id = db.Column(db.Integer, db.ForeignKey("veiculos.id"), nullable=False)
    cliente_id = db.Column(db.Integer, db.ForeignKey("clientes.id"), nullable=False)
    data_venda = db.Column(db.Date, nullable=False)
    valor_venda = db.Column(db.Numeric(12, 2), nullable=False)
    forma_pagamento = db.Column(db.String(30), nullable=False)
    status = db.Column(db.String(20), nullable=False, default="Vendido")

    veiculo = db.relationship("Veiculo")
    cliente = db.relationship("Cliente")

    def to_dict(self):
        return {
            "id": self.id,
            "veiculo": self.veiculo.to_dict(),
            "cliente": self.cliente.to_dict(),
            "data_venda": self.data_venda.isoformat(),
            "valor_venda": float(self.valor_venda),
            "forma_pagamento": self.forma_pagamento,
            "status": self.status,
        }
