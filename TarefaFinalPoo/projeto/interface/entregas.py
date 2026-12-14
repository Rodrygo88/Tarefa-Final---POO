import streamlit as st

from modelos.venda import Venda
from servico import Servico

from .componentes import exibir_vendas


class VisualizarEntregasUI:
    def __init__(self, servico=None):
        self.servico = servico or Servico()

    def exibir(self, entregador):
        entregas = self.servico.listar_entregas_entregador(entregador.id)
        venda_id = exibir_vendas(
            self.servico,
            entregas,
            titulo="Visualizar minhas entregas",
            mostrar_cliente=True,
        )

        if venda_id is None:
            return

        venda_selecionada = self.servico.listar_id_venda(venda_id)
        if venda_selecionada.situacao_entrega == Venda.PEDIDO_ENTREGUE:
            st.info("Este pedido já foi entregue.")
            return

        if venda_selecionada.situacao_entrega != Venda.PEDIDO_ENVIADO:
            st.info("Este pedido ainda não foi enviado para entrega.")
            return

        if st.button("Confirmar entrega", type="primary"):
            try:
                self.servico.confirmar_entrega(venda_id, entregador.id)
                st.success("Entrega confirmada.")
                st.rerun()
            except ValueError as erro:
                st.error(str(erro))
