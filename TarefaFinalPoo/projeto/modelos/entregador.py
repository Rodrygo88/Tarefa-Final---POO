from .base import Modelo


class Entregador(Modelo):
    campos = ("id", "nome", "email", "senha")

    def __init__(self, id, nome, email, senha=""):
        self.__id = id
        self.nome = nome
        self.email = email
        self.senha = senha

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
        self.__nome = self.validar_texto(valor, "Nome do entregador")

    @property
    def email(self):
        return self.__email

    @email.setter
    def email(self, valor):
        self.__email = self.validar_texto(valor, "E-mail")

    @property
    def senha(self):
        return self.__senha

    @senha.setter
    def senha(self, valor):
        self.__senha = self.validar_texto(valor, "Senha", aparar=False)

    def __str__(self):
        return f"{self.id} - {self.nome} ({self.email})"
