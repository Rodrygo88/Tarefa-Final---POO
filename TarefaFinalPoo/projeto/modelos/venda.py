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
        "cupom_codigo",
        "desconto",
    )

    def __init__(
        self,
        id,
        cliente_id,
        data,
        total=0.0,
        entregador_id=None,
        situacao_entrega=PEDIDO_REALIZADO,
        cupom_codigo=None,
        desconto=0.0,
    ):
        self.__id = id
        self.cliente_id = cliente_id
        self.data = data
        self.total = total
        self.entregador_id = entregador_id
        self.situacao_entrega = situacao_entrega
        self.cupom_codigo = cupom_codigo
        self.desconto = desconto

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
        self.__total = round(
            self.validar_valor_nao_negativo(valor, "Total da venda"),
            2,
        )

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
    def cupom_codigo(self):
        return self.__cupom_codigo

    @cupom_codigo.setter
    def cupom_codigo(self, valor):
        if valor is None or valor == "":
            self.__cupom_codigo = None
            return

        self.__cupom_codigo = self.validar_texto(valor, "Código do cupom").upper()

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
        return (
            f"Venda {self.id} | Cliente: {self.cliente_id} | "
            f"{self.data} | R$ {self.total:.2f}"
        )
