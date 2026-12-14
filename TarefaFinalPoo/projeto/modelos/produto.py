from .base import Modelo


class Produto(Modelo):
    campos = (
        "id",
        "nome",
        "preco",
        "estoque",
        "categoria_id",
        "imagem",
        "descricao",
    )

    def __init__(
        self,
        id,
        nome,
        preco,
        estoque,
        categoria_id,
        imagem=None,
        descricao="",
    ):
        self.__id = id
        self.nome = nome
        self.preco = preco
        self.estoque = estoque
        self.categoria_id = categoria_id
        self.imagem = imagem
        self.descricao = descricao

    @property
    def id(self):
        return self.__id

    @id.setter
    def id(self, valor):
        self.__id = valor

    @property
    def nome(self):
        return self.__nome

    @nome.setter
    def nome(self, valor):
        self.__nome = self.validar_texto(valor, "Descrição do produto")

    @property
    def preco(self):
        return self.__preco

    @preco.setter
    def preco(self, valor):
        self.__preco = self.validar_valor_nao_negativo(valor, "Preço")

    @property
    def estoque(self):
        return self.__estoque

    @estoque.setter
    def estoque(self, valor):
        mensagem_erro = "Estoque deve ser um número inteiro não negativo."
        if isinstance(valor, bool):
            raise ValueError(mensagem_erro)

        try:
            estoque_inteiro = int(valor)
        except (TypeError, ValueError):
            raise ValueError(mensagem_erro) from None

        if estoque_inteiro != valor or estoque_inteiro < 0:
            raise ValueError(mensagem_erro)

        self.__estoque = estoque_inteiro

    @property
    def categoria_id(self):
        return self.__categoria_id

    @categoria_id.setter
    def categoria_id(self, valor):
        self.__categoria_id = valor

    @property
    def imagem(self):
        return self.__imagem

    @imagem.setter
    def imagem(self, valor):
        if valor is None or valor == "":
            self.__imagem = None
            return

        self.__imagem = self.validar_texto(valor, "Imagem do produto")

    @property
    def descricao(self):
        return self.__descricao

    @descricao.setter
    def descricao(self, valor):
        if valor is None or valor == "":
            self.__descricao = ""
            return

        self.__descricao = self.validar_texto(valor, "Descrição do produto")

    def __str__(self):
        return (
            f"{self.id} - {self.nome} | R$ {self.preco:.2f} | "
            f"Estoque: {self.estoque} | Categoria: {self.categoria_id} | "
            f"Descrição: {self.descricao}"
        )
