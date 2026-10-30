from app.models import Cliente
from app.repositories.cliente_repository import ClienteRepository
from app.repositories.venda_repository import VendaRepository
from app.utils.exceptions import ConflitoErro, NaoEncontradoErro
from app.utils.validators import (
    validar_email,
    validar_telefone,
    validar_texto_obrigatorio,
)


class ClienteService:
    @staticmethod
    def _checar_duplicidade(email, telefone, ignorar_id=None):
        existente = ClienteRepository.buscar_por_telefone(telefone)
        if existente and existente.id != ignorar_id:
            raise ConflitoErro("Telefone já cadastrado para outro cliente.")
        existente = ClienteRepository.buscar_por_email(email)
        if existente and existente.id != ignorar_id:
            raise ConflitoErro("E-mail já cadastrado para outro cliente.")

    @staticmethod
    def cadastrar(dados):
        nome = validar_texto_obrigatorio(dados.get("nome"), "nome")
        email = validar_email(dados.get("email"))
        telefone = validar_telefone(dados.get("telefone"))
        ClienteService._checar_duplicidade(email, telefone)

        cliente = Cliente(nome=nome, email=email, telefone=telefone)
        ClienteRepository.adicionar(cliente)
        ClienteRepository.commit()
        return cliente

    @staticmethod
    def atualizar(cliente_id, dados):
        cliente = ClienteService.buscar(cliente_id)
        nome = validar_texto_obrigatorio(dados.get("nome", cliente.nome), "nome")
        email = validar_email(dados.get("email", cliente.email))
        telefone = validar_telefone(dados.get("telefone", cliente.telefone))
        ClienteService._checar_duplicidade(email, telefone, ignorar_id=cliente.id)

        cliente.nome, cliente.email, cliente.telefone = nome, email, telefone
        ClienteRepository.commit()
        return cliente

    @staticmethod
    def buscar(cliente_id):
        cliente = ClienteRepository.buscar_por_id(cliente_id)
        if not cliente:
            raise NaoEncontradoErro("Cliente não encontrado.")
        return cliente

    @staticmethod
    def listar():
        return ClienteRepository.listar()

    @staticmethod
    def remover(cliente_id):
        cliente = ClienteService.buscar(cliente_id)
        if VendaRepository.existe_para_cliente(cliente.id):
            raise ConflitoErro("Não é possível remover: o cliente possui vendas registradas.")
        ClienteRepository.remover(cliente)
        ClienteRepository.commit()
