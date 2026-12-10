from datetime import date, datetime

from .base import Modelo


class Venda(Modelo):
    PEDIDO_REALIZADO = "Pedido realizado"
    PEDIDO_ENVIADO = "Pedido enviado"
    PEDIDO_ENTREGUE = "Pedido entregue"
    SITUACOES_ENTREGA = (
        PEDIDO_REALIZADO,
        PEDIDO_ENVIADO,
        PEDIDO_ENTREGUE,
    )

    campos = (
        "id",
        "cliente_id",
        "data",
        "total",
        "entregador_id",
        "situacao_entrega",
        "nota_entregador",
    )

    def __init__(
        self,
        id,
        cliente_id,
        data,
        total=0.0,
        entregador_id=None,
        situacao_entrega=PEDIDO_REALIZADO,
        nota_entregador=None,
    ):
        self.__id = id
        self.cliente_id = cliente_id
        self.data = data
        self.total = total
        self.entregador_id = entregador_id
        self.situacao_entrega = situacao_entrega
        self.nota_entregador = nota_entregador

    @property
    def id(self):
        return self.__id

    @id.setter
    def id(self, valor):
        self.__id = valor

    @property
    def cliente_id(self):
        return self.__cliente_id

    @cliente_id.setter
    def cliente_id(self, valor):
        self.__cliente_id = valor

    @property
    def data(self):
        return self.__data

    @data.setter
    def data(self, valor):
        try:
            if isinstance(valor, datetime):
                data_venda = valor
                texto_data = valor.strftime("%d/%m/%Y %H:%M")
            elif isinstance(valor, date):
                data_venda = datetime.combine(valor, datetime.min.time())
                texto_data = data_venda.strftime("%d/%m/%Y %H:%M")
            else:
                data_venda = datetime.strptime(valor, "%d/%m/%Y %H:%M")
                texto_data = valor
        except (TypeError, ValueError):
            raise ValueError("Data da venda inválida.") from None

        if data_venda > datetime.now():
            raise ValueError("A data da venda não pode estar no futuro.")

        self.__data = texto_data

    @property
    def total(self):
        return self.__total

    @total.setter
    def total(self, valor):
        self.__total = valor

    @property
    def entregador_id(self):
        return self.__entregador_id

    @entregador_id.setter
    def entregador_id(self, valor):
        self.__entregador_id = valor

    @property
    def situacao_entrega(self):
        return self.__situacao_entrega

    @situacao_entrega.setter
    def situacao_entrega(self, valor):
        if valor not in self.SITUACOES_ENTREGA:
            raise ValueError("Situação de entrega inválida.")
        self.__situacao_entrega = valor

    @property
    def nota_entregador(self):
        return self.__nota_entregador

    @nota_entregador.setter
    def nota_entregador(self, valor):
        if valor is None:
            self.__nota_entregador = None
            return

        if isinstance(valor, bool) or not isinstance(valor, int):
            raise ValueError("A nota deve ser um número inteiro de 1 a 5.")
        if valor < 1 or valor > 5:
            raise ValueError("A nota deve estar entre 1 e 5 estrelas.")

        self.__nota_entregador = valor

    def __str__(self):
        return (
            f"Venda {self.id} | Cliente: {self.cliente_id} | "
            f"{self.data} | R$ {self.total:.2f}"
        )
