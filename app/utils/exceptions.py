class ErroDeNegocio(Exception):
    status_code = 400

    def __init__(self, mensagem, status_code=None):
        super().__init__(mensagem)
        self.mensagem = mensagem
        if status_code:
            self.status_code = status_code


class ValidacaoErro(ErroDeNegocio):
    status_code = 400


class NaoAutorizadoErro(ErroDeNegocio):
    status_code = 401


class NaoEncontradoErro(ErroDeNegocio):
    status_code = 404


class ConflitoErro(ErroDeNegocio):
    status_code = 409
