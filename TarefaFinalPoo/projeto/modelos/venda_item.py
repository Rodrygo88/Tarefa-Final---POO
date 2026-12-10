from .base import Modelo


class VendaItem(Modelo):
    campos = ("id", "venda_id", "produto_id", "quantidade", "preco_unitario")

    def __init__(self, id, venda_id, produto_id, quantidade, preco_unitario):
        self.__id = id
        self.venda_id = venda_id
        self.produto_id = produto_id
        self.quantidade = quantidade
        self.preco_unitario = preco_unitario

    @property
    def id(self):
        return self.__id

    @id.setter
    def id(self, valor):
        self.__id = valor

    @property
    def venda_id(self):
        return self.__venda_id

    @venda_id.setter
    def venda_id(self, valor):
        self.__venda_id = valor

    @property
    def produto_id(self):
        return self.__produto_id

    @produto_id.setter
    def produto_id(self, valor):
        self.__produto_id = valor

    @property
    def quantidade(self):
        return self.__quantidade

    @quantidade.setter
    def quantidade(self, valor):
        if isinstance(valor, bool):
            raise ValueError("Quantidade não pode ser negativa.")

        try:
            quantidade_inteira = int(valor)
        except (TypeError, ValueError):
            raise ValueError(
                "Quantidade deve ser um número inteiro não negativo."
            ) from None

        if quantidade_inteira != valor or quantidade_inteira < 0:
            raise ValueError("Quantidade não pode ser negativa.")

        self.__quantidade = quantidade_inteira

    @property
    def preco_unitario(self):
        return self.__preco_unitario

    @preco_unitario.setter
    def preco_unitario(self, valor):
        self.__preco_unitario = self.validar_valor_nao_negativo(
            valor, "Preço unitário"
        )

    @property
    def subtotal(self):
        return self.quantidade * self.preco_unitario

    def __str__(self):
        return (
            f"Item {self.id} | Venda: {self.venda_id} | "
            f"Produto: {self.produto_id} | Quantidade: {self.quantidade} | "
            f"Subtotal: R$ {self.subtotal:.2f}"
        )
