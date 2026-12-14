import streamlit as st

from servico import Servico

from .componentes import exibir_produto_com_detalhe


class ListarProdutosUI:
    def __init__(self, servico=None):
        self.servico = servico or Servico()

    def exibir(self):
        st.title("Listar produtos")
        produtos = self.servico.listar_produtos()

        categorias = {}
        for categoria in self.servico.listar_categorias():
            categorias[categoria.id] = categoria.nome

        if not produtos:
            st.info("Nenhum produto cadastrado.")
        else:
            for produto in produtos:
                nome_categoria = categorias.get(
                    produto.categoria_id,
                    f"ID {produto.categoria_id}",
                )
                detalhe = (
                    f"{nome_categoria} · R$ {produto.preco:.2f} · "
                    f"Estoque: {produto.estoque}"
                )
                exibir_produto_com_detalhe(produto, detalhe)

        produtos_disponiveis = []
        for produto in produtos:
            if produto.estoque > 0:
                produtos_disponiveis.append(produto)

        if not produtos_disponiveis:
            st.info("Não há produtos disponíveis para adicionar ao carrinho.")
            return

        produtos_por_id = {}
        for produto in produtos_disponiveis:
            produtos_por_id[produto.id] = produto

        def formatar_produto(produto_id_selecionado):
            produto_selecionado = produtos_por_id[produto_id_selecionado]
            return (
                f"{produto_selecionado.nome} — "
                f"R$ {produto_selecionado.preco:.2f}"
            )

        produto_id = st.selectbox(
            "Produto",
            list(produtos_por_id),
            format_func=formatar_produto,
        )
        produto = produtos_por_id[produto_id]
        quantidade = st.number_input(
            "Quantidade",
            min_value=1,
            max_value=int(produto.estoque),
            value=1,
            step=1,
        )

        if st.button("Inserir produto no carrinho"):
            carrinho = st.session_state.setdefault("carrinho", {})
            quantidade_atual = carrinho.get(produto_id, 0)
            nova_quantidade = quantidade_atual + int(quantidade)

            if nova_quantidade > produto.estoque:
                st.error("A quantidade ultrapassa o estoque disponível.")
            else:
                carrinho[produto_id] = nova_quantidade
                cliente_id = st.session_state["usuario_id"]
                self.servico.registrar_carrinho(cliente_id, carrinho)
                st.success(f"{produto.nome} adicionado ao carrinho.")


class CarrinhoUI:
    def __init__(self, servico=None):
        self.servico = servico or Servico()

    def exibir(self, cliente):
        st.title("Visualizar o carrinho")
        carrinho = st.session_state.setdefault("carrinho", {})
        if not carrinho:
            st.info("O carrinho está vazio.")
            return

        produtos = {}
        for produto in self.servico.listar_produtos():
            produtos[produto.id] = produto

        total = 0.0
        for produto_id, quantidade in carrinho.items():
            produto = produtos.get(produto_id)
            if produto is None:
                st.write(f"Produto ID {produto_id} não encontrado")
                continue

            subtotal = produto.preco * quantidade
            total += subtotal
            exibir_produto_com_detalhe(
                produto,
                f"Quantidade: {quantidade} · R$ {produto.preco:.2f} cada · "
                f"Subtotal: R$ {subtotal:.2f}",
            )

        total = round(total, 2)
        cupom_codigo = st.text_input(
            "Código do cupom de desconto",
            key=f"cupom_compra_{cliente.id}",
        )
        desconto = 0.0
        cupom_valido = True
        if cupom_codigo.strip():
            try:
                cupom, desconto = self.servico.validar_cupom(
                    cupom_codigo,
                    total,
                )
                st.success(f"Cupom {cupom.codigo} aplicado.")
            except ValueError as erro:
                cupom_valido = False
                st.error(str(erro))

        total_final = round(max(0.0, total - desconto), 2)
        st.write(f"Valor original: R$ {total:.2f}")
        st.write(f"Desconto aplicado: R$ {desconto:.2f}")
        st.subheader(f"Valor final: R$ {total_final:.2f}")

        if st.button(
            "Comprar o carrinho",
            type="primary",
            disabled=not cupom_valido,
        ):
            try:
                venda = self.servico.comprar_carrinho(
                    cliente.id,
                    carrinho,
                    cupom_codigo or None,
                )
                carrinho.clear()
                self.servico.registrar_carrinho(cliente.id, carrinho)
                st.success(f"Compra confirmada. Número da venda: {venda.id}.")
            except ValueError as erro:
                st.error(str(erro))
