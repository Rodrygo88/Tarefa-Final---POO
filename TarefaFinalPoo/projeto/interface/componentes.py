import streamlit as st

from modelos.venda import Venda

from .imagens import obter_caminho_imagem


def exibir_produto_com_detalhe(produto, detalhe, largura=130):
    caminho_imagem = obter_caminho_imagem(produto.imagem)
    coluna_imagem, coluna_detalhe = st.columns([1, 4])

    with coluna_imagem:
        if caminho_imagem is not None:
            st.image(str(caminho_imagem), width=largura)

    with coluna_detalhe:
        st.markdown(f"**{produto.nome}**")
        st.caption(detalhe)

    st.divider()


def mostrar_registros(registros, converter=None):
    if not registros:
        st.info("Nenhum registro cadastrado.")
        return

    linhas = []
    for registro in registros:
        if converter is None:
            linha = registro.to_dict()
        else:
            linha = converter(registro)
        linhas.append(linha)

    st.dataframe(linhas, use_container_width=True, hide_index=True)


def exibir_vendas(
    servico,
    vendas,
    administrador=False,
    titulo=None,
    mostrar_cliente=False,
):
    if titulo is not None:
        st.title(titulo)
    elif administrador:
        st.title("Listar as vendas")
    else:
        st.title("Listar minhas compras")

    if not vendas:
        st.info("Nenhuma compra cadastrada.")
        return

    clientes = {}
    for cliente in servico.listar_clientes():
        clientes[cliente.id] = cliente

    entregadores = {}
    if administrador:
        for entregador in servico.listar_entregadores():
            entregadores[entregador.id] = entregador

    linhas = []
    for venda in vendas:
        linha = {
            "Venda": venda.id,
            "Data": venda.data,
            "Total (R$)": f"{venda.total:.2f}",
            "Situação da entrega": venda.situacao_entrega,
        }

        if venda.nota_entregador is None:
            linha["Avaliação do entregador"] = "Ainda não avaliado"
        else:
            linha["Avaliação do entregador"] = "⭐" * venda.nota_entregador

        if administrador or mostrar_cliente:
            cliente = clientes.get(venda.cliente_id)
            if cliente is None:
                linha["Cliente"] = f"ID {venda.cliente_id}"
            else:
                linha["Cliente"] = cliente.nome

            if administrador:
                if cliente is None:
                    linha["E-mail"] = ""
                else:
                    linha["E-mail"] = cliente.email

        if administrador:
            entregador = entregadores.get(venda.entregador_id)
            if entregador is None:
                linha["Entregador"] = "Não atribuído"
            else:
                linha["Entregador"] = entregador.nome

        linhas.append(linha)

    st.dataframe(linhas, use_container_width=True, hide_index=True)

    vendas_por_id = {}
    for venda in vendas:
        vendas_por_id[venda.id] = venda

    def formatar_venda(identificador_venda):
        venda_selecionada = vendas_por_id[identificador_venda]
        return f"Venda {identificador_venda} — {venda_selecionada.data}"

    venda_id = st.selectbox(
        "Venda para visualizar",
        list(vendas_por_id),
        format_func=formatar_venda,
    )

    produtos = {}
    for produto in servico.listar_produtos():
        produtos[produto.id] = produto

    itens = servico.listar_itens_venda(venda_id)
    if not itens:
        st.info("Esta venda não possui itens cadastrados.")
    else:
        st.subheader("Produtos da venda")
        for item_venda in itens:
            produto = produtos.get(item_venda.produto_id)
            if produto is None:
                st.write(f"Produto ID {item_venda.produto_id} não encontrado")
            else:
                exibir_produto_com_detalhe(
                    produto,
                    f"Quantidade: {item_venda.quantidade} · "
                    f"R$ {item_venda.preco_unitario:.2f} cada · "
                    f"Subtotal: R$ {item_venda.subtotal:.2f}",
                )

    return venda_id


def exibir_avaliacao_entregador(servico, venda_id, cliente_id):
    venda = servico.listar_id_venda(venda_id)
    if venda is None or venda.cliente_id != cliente_id:
        return

    if venda.situacao_entrega != Venda.PEDIDO_ENTREGUE:
        st.info("Você poderá avaliar o entregador depois que o pedido for entregue.")
        return

    if venda.entregador_id is None:
        st.info("Este pedido não possui um entregador atribuído.")
        return

    entregador = servico.listar_id_entregador(venda.entregador_id)
    if entregador is None:
        st.info("O entregador deste pedido não foi encontrado.")
        return

    st.subheader(f"Avalie a entrega de {entregador.nome}")
    if venda.nota_entregador is not None:
        st.caption(
            f"Sua nota atual: {'⭐' * venda.nota_entregador}. "
            "Você pode alterá-la."
        )

    def formatar_nota(nota):
        if nota == 0:
            return "Selecione uma nota"
        return "⭐" * nota

    nota_atual = 0
    if venda.nota_entregador is not None:
        nota_atual = venda.nota_entregador

    with st.form(f"avaliar_entregador_{venda.id}"):
        nota = st.radio(
            "Nota (de 1 a 5 estrelas)",
            [0, 1, 2, 3, 4, 5],
            index=nota_atual,
            format_func=formatar_nota,
            horizontal=True,
            key=f"nota_entregador_{venda.id}",
        )
        enviado = st.form_submit_button("Salvar avaliação")

    if not enviado:
        return

    if nota == 0:
        st.error("Selecione uma nota de 1 a 5 estrelas.")
        return

    try:
        servico.avaliar_entregador(venda.id, cliente_id, nota)
        st.success("Sua avaliação foi salva.")
        st.rerun()
    except ValueError as erro:
        st.error(str(erro))
