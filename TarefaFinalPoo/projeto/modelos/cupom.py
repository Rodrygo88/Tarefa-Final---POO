from .base import Modelo


class Cupom(Modelo):
    campos = ("id", "codigo", "desconto")

    def __init__(self, id, codigo, desconto):
        self.__id = id
        self.codigo = codigo
        self.desconto = desconto

    @property
    def id(self):
        return self.__id

    @id.setter
    def id(self, valor):
        self.__id = valor

    @property
    def codigo(self):
        return self.__codigo

    @codigo.setter
    def codigo(self, valor):
        self.__codigo = self.validar_texto(valor, "Código do cupom").upper()

    @property
    def desconto(self):
        return self.__desconto

    @desconto.setter
    def desconto(self, valor):
        self.__desconto = round(
            self.validar_valor_nao_negativo(valor, "Desconto"),
            2,
        )

    def __str__(self):
        return f"{self.codigo} - R$ {self.desconto:.2f}"
