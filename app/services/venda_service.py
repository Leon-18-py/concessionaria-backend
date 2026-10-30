from app.models import Venda
from app.repositories.cliente_repository import ClienteRepository
from app.repositories.veiculo_repository import VeiculoRepository
from app.repositories.venda_repository import VendaRepository
from app.utils.exceptions import ConflitoErro, NaoEncontradoErro
from app.utils.validators import (
    validar_data,
    validar_forma_pagamento,
    validar_numero_positivo,
    validar_texto_obrigatorio,
)


class VendaService:
    @staticmethod
    def realizar(dados):
        placa = validar_texto_obrigatorio(dados.get("placa"), "placa").upper().replace("-", "")
        forma_pagamento = validar_forma_pagamento(dados.get("forma_pagamento"))
        data_venda = validar_data(dados.get("data_venda"))

        try:
            id_cliente = int(dados.get("cliente_id"))
        except (TypeError, ValueError):
            from app.utils.exceptions import ValidacaoErro

            raise ValidacaoErro("O campo 'cliente_id' é obrigatório e deve ser inteiro.")

        cliente = ClienteRepository.buscar_por_id(id_cliente)
        if not cliente:
            raise NaoEncontradoErro("Cliente não encontrado.")

        veiculo = VeiculoRepository.buscar_por_placa(placa, bloquear=True)
        if not veiculo:
            raise NaoEncontradoErro("Veículo não encontrado.")
        if not veiculo.disponivel:
            VeiculoRepository.rollback()
            raise ConflitoErro("Veículo indisponível para venda.")

        if dados.get("valor_venda") is None:
            valor = float(veiculo.preco)
        else:
            valor = validar_numero_positivo(dados["valor_venda"], "valor_venda")

        venda = Venda(
            veiculo=veiculo,
            cliente=cliente,
            data_venda=data_venda,
            valor_venda=valor,
            forma_pagamento=forma_pagamento,
            status="Vendido",
        )
        veiculo.disponivel = False
        VendaRepository.adicionar(venda)
        VendaRepository.commit()
        return venda

    @staticmethod
    def listar():
        return VendaRepository.listar()
