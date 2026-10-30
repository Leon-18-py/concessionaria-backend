from app.models import Veiculo
from app.repositories.veiculo_repository import VeiculoRepository
from app.repositories.venda_repository import VendaRepository
from app.utils.exceptions import ConflitoErro, NaoEncontradoErro, ValidacaoErro
from app.utils.validators import (
    validar_ano,
    validar_numero_positivo,
    validar_texto_obrigatorio,
)


class VeiculoService:
    @staticmethod
    def _normalizar_placa(placa):
        return validar_texto_obrigatorio(placa, "placa").upper().replace("-", "")

    @staticmethod
    def adicionar(dados):
        marca = validar_texto_obrigatorio(dados.get("marca"), "marca")
        modelo = validar_texto_obrigatorio(dados.get("modelo"), "modelo")
        ano = validar_ano(dados.get("ano"))
        placa = VeiculoService._normalizar_placa(dados.get("placa"))
        preco = validar_numero_positivo(dados.get("preco"), "preco")

        if VeiculoRepository.buscar_por_placa(placa):
            raise ConflitoErro("Já existe um veículo cadastrado com esta placa.")

        veiculo = Veiculo(
            marca=marca, modelo=modelo, ano=ano, placa=placa, preco=preco, disponivel=True
        )
        VeiculoRepository.adicionar(veiculo)
        VeiculoRepository.commit()
        return veiculo

    @staticmethod
    def buscar_por_placa(placa):
        veiculo = VeiculoRepository.buscar_por_placa(VeiculoService._normalizar_placa(placa))
        if not veiculo:
            raise NaoEncontradoErro("Veículo não encontrado.")
        return veiculo

    @staticmethod
    def atualizar(placa, dados):
        veiculo = VeiculoService.buscar_por_placa(placa)
        if "preco" not in dados and "disponivel" not in dados:
            raise ValidacaoErro("Informe 'preco' e/ou 'disponivel' para atualizar.")
        if "preco" in dados:
            veiculo.preco = validar_numero_positivo(dados["preco"], "preco")
        if "disponivel" in dados:
            if not isinstance(dados["disponivel"], bool):
                raise ValidacaoErro("O campo 'disponivel' deve ser true ou false.")
            veiculo.disponivel = dados["disponivel"]
        VeiculoRepository.commit()
        return veiculo

    @staticmethod
    def remover(placa):
        veiculo = VeiculoService.buscar_por_placa(placa)
        if VendaRepository.existe_para_veiculo(veiculo.id):
            raise ConflitoErro("Não é possível remover: o veículo possui venda registrada.")
        VeiculoRepository.remover(veiculo)
        VeiculoRepository.commit()

    @staticmethod
    def listar():
        return VeiculoRepository.listar()

    @staticmethod
    def listar_disponiveis(marca=None, modelo=None):
        return VeiculoRepository.buscar_disponiveis(marca, modelo)
