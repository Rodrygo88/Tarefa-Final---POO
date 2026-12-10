from .base import Modelo


class Categoria(Modelo):
    campos = ("id", "nome")

    def __init__(self, id, nome):
        self.__id = id
        self.nome = nome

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
        self.__nome = self.validar_texto(valor, "Descrição da categoria")

    def __str__(self):
        return f"{self.id} - {self.nome}"
