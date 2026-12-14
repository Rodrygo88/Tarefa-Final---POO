import streamlit as st

from modelos.venda import Venda
from servico import Servico

from .componentes import mostrar_registros
from .imagens import salvar_imagem_produto


class GerenciarClienteUI:
    def __init__(self, servico=None):
        self.servico = servico or Servico()

    def exibir(self):
        st.title("Gerenciar clientes")
        clientes = self.servico.listar_clientes()

        def converter_cliente(cliente):
            return {
                "ID": cliente.id,
                "Nome": cliente.nome,
                "E-mail": cliente.email,
            }

        mostrar_registros(clientes, converter_cliente)

        with st.expander("Inserir cliente", expanded=not clientes):
            with st.form("inserir_cliente", clear_on_submit=True):
                nome = st.text_input("Nome")
                email = st.text_input("E-mail")
                senha = st.text_input("Senha", type="password")
                enviado = st.form_submit_button("Cadastrar")
            if enviado:
                if not nome.strip() or not email.strip() or not senha:
                    st.error("Preencha o nome, o e-mail e a senha.")
                else:
                    try:
                        self.servico.inserir_cliente(nome.strip(), email.strip(), senha)
                        st.success("Cliente cadastrado.")
                        st.rerun()
                    except ValueError as erro:
                        st.error(str(erro))

        if clientes:
            ids_clientes = []
            clientes_por_id = {}
            for cliente_cadastrado in clientes:
                ids_clientes.append(cliente_cadastrado.id)
                clientes_por_id[cliente_cadastrado.id] = cliente_cadastrado

            def formatar_cliente(identificador_cliente):
                cliente_selecionado = clientes_por_id[identificador_cliente]
                return f"{identificador_cliente} - {cliente_selecionado.nome}"

            with st.expander("Atualizar cliente"):
                id_cliente = st.selectbox(
                    "Cliente",
                    ids_clientes,
                    format_func=formatar_cliente,
                    key="cliente_atualizar",
                )
                cliente = clientes_por_id[id_cliente]
                with st.form("atualizar_cliente"):
                    nome = st.text_input("Nome", value=cliente.nome)
                    email = st.text_input("E-mail", value=cliente.email)
                    enviado = st.form_submit_button("Salvar alterações")
                if enviado:
                    if not nome.strip() or not email.strip():
                        st.error("Preencha o nome e o e-mail.")
                    else:
                        try:
                            atualizado = self.servico.atualizar_cliente(
                                id_cliente,
                                nome.strip(),
                                email.strip(),
                            )
                            if atualizado:
                                st.success("Cliente atualizado.")
                                st.rerun()
                            else:
                                st.error("Cliente não encontrado.")
                        except ValueError as erro:
                            st.error(str(erro))

            with st.expander("Excluir cliente"):
                id_cliente = st.selectbox(
                    "Cliente para excluir",
                    ids_clientes,
                    format_func=formatar_cliente,
                    key="cliente_excluir",
                )
                if st.button("Excluir cliente", type="secondary"):
                    try:
                        if self.servico.excluir_cliente(id_cliente):
                            st.success("Cliente excluído.")
                            st.rerun()
                        else:
                            st.error("Cliente não encontrado.")
                    except ValueError as erro:
                        st.error(str(erro))


class GerenciarCategoriaUI:
    def __init__(self, servico=None):
        self.servico = servico or Servico()

    def exibir(self):
        st.title("Gerenciar categorias")
        categorias = self.servico.listar_categorias()
        mostrar_registros(categorias)

        with st.expander("Inserir categoria", expanded=not categorias):
            with st.form("inserir_categoria", clear_on_submit=True):
                nome = st.text_input("Nome da categoria")
                enviado = st.form_submit_button("Cadastrar")
            if enviado:
                if not nome.strip():
                    st.error("Informe o nome da categoria.")
                else:
                    try:
                        self.servico.inserir_categoria(nome.strip())
                        st.success("Categoria cadastrada.")
                        st.rerun()
                    except ValueError as erro:
                        st.error(str(erro))

        if categorias:
            ids_categorias = []
            categorias_por_id = {}
            for categoria_cadastrada in categorias:
                ids_categorias.append(categoria_cadastrada.id)
                categorias_por_id[categoria_cadastrada.id] = categoria_cadastrada

            def formatar_categoria(identificador_categoria):
                categoria_selecionada = categorias_por_id[identificador_categoria]
                return f"{identificador_categoria} - {categoria_selecionada.nome}"

            with st.expander("Atualizar categoria"):
                id_categoria = st.selectbox(
                    "Categoria",
                    ids_categorias,
                    format_func=formatar_categoria,
                    key="categoria_atualizar",
                )
                with st.form("atualizar_categoria"):
                    nome = st.text_input("Nome", value=categorias_por_id[id_categoria].nome)
                    enviado = st.form_submit_button("Salvar alterações")
                if enviado:
                    if not nome.strip():
                        st.error("Informe o nome da categoria.")
                    else:
                        try:
                            if self.servico.atualizar_categoria(id_categoria, nome.strip()):
                                st.success("Categoria atualizada.")
                                st.rerun()
                            else:
                                st.error("Categoria não encontrada.")
                        except ValueError as erro:
                            st.error(str(erro))

            with st.expander("Excluir categoria"):
                id_categoria = st.selectbox(
                    "Categoria para excluir",
                    ids_categorias,
                    format_func=formatar_categoria,
                    key="categoria_excluir",
                )
                if st.button("Excluir categoria", type="secondary"):
                    try:
                        if self.servico.excluir_categoria(id_categoria):
                            st.success("Categoria excluída.")
                            st.rerun()
                        else:
                            st.error("Categoria não encontrada.")
                    except ValueError as erro:
                        st.error(str(erro))


class GerenciarProdutoUI:
    def __init__(self, servico=None):
        self.servico = servico or Servico()

    def exibir(self):
        st.title("Gerenciar produtos")
        produtos = self.servico.listar_produtos()
        categorias = self.servico.listar_categorias()

        nomes_categoria = {}
        for categoria in categorias:
            nomes_categoria[categoria.id] = categoria.nome

        def converter_produto(produto):
            nome_categoria = nomes_categoria.get(
                produto.categoria_id,
                f"ID {produto.categoria_id}",
            )
            return {
                "ID": produto.id,
                "Nome": produto.nome,
                "Descrição": produto.descricao,
                "Preço (R$)": f"{produto.preco:.2f}",
                "Estoque": produto.estoque,
                "Categoria": nome_categoria,
            }

        mostrar_registros(produtos, converter_produto)

        if not categorias:
            st.info("Cadastre uma categoria antes de inserir produtos.")
            return

        categoria_ids = []
        for categoria in categorias:
            categoria_ids.append(categoria.id)

        def formatar_categoria(categoria_id):
            return nomes_categoria[categoria_id]

        with st.expander("Inserir produto", expanded=not produtos):
            with st.form("inserir_produto", clear_on_submit=True):
                nome = st.text_input("Nome do produto")
                descricao = st.text_area("Descrição do produto")
                preco = st.number_input(
                    "Preço (R$)", min_value=0.0, step=0.5, format="%.2f"
                )
                estoque = st.number_input(
                    "Estoque inicial", min_value=0, step=1
                )
                imagem_enviada = st.file_uploader(
                    "Imagem do produto",
                    type=["png", "jpg", "jpeg"],
                )
                categoria_id = st.selectbox(
                    "Categoria",
                    categoria_ids,
                    format_func=formatar_categoria,
                )
                enviado = st.form_submit_button("Cadastrar")
            if enviado:
                if not nome.strip():
                    st.error("Informe o nome do produto.")
                elif imagem_enviada is None:
                    st.error("Envie uma imagem para o produto.")
                else:
                    try:
                        caminho_imagem = salvar_imagem_produto(imagem_enviada)
                        self.servico.inserir_produto(
                            nome.strip(),
                            preco,
                            int(estoque),
                            categoria_id,
                            caminho_imagem,
                            descricao=descricao,
                        )
                        st.success("Produto cadastrado.")
                        st.rerun()
                    except ValueError as erro:
                        st.error(str(erro))

        if produtos:
            ids_produtos = []
            produtos_por_id = {}
            for produto_cadastrado in produtos:
                ids_produtos.append(produto_cadastrado.id)
                produtos_por_id[produto_cadastrado.id] = produto_cadastrado

            def formatar_produto(identificador_produto):
                produto_selecionado = produtos_por_id[identificador_produto]
                return f"{identificador_produto} - {produto_selecionado.nome}"

            with st.expander("Atualizar produto"):
                id_produto = st.selectbox(
                    "Produto",
                    ids_produtos,
                    format_func=formatar_produto,
                    key="produto_atualizar",
                )
                produto = produtos_por_id[id_produto]
                with st.form("atualizar_produto"):
                    nome = st.text_input("Nome", value=produto.nome)
                    descricao = st.text_area(
                        "Descrição do produto",
                        value=produto.descricao,
                    )
                    preco = st.number_input(
                        "Preço (R$)",
                        min_value=0.0,
                        value=float(produto.preco),
                        step=0.5,
                        format="%.2f",
                    )
                    estoque = st.number_input(
                        "Estoque",
                        min_value=0,
                        value=int(produto.estoque),
                        step=1,
                    )
                    imagem_enviada = st.file_uploader(
                        "Substituir imagem do produto",
                        type=["png", "jpg", "jpeg"],
                        key=f"produto_imagem_editar_{produto.id}",
                    )
                    if produto.categoria_id in categoria_ids:
                        indice = categoria_ids.index(produto.categoria_id)
                    else:
                        indice = 0
                    categoria_id = st.selectbox(
                        "Categoria",
                        categoria_ids,
                        index=indice,
                        format_func=formatar_categoria,
                        key="produto_categoria_editar",
                    )
                    enviado = st.form_submit_button("Salvar alterações")
                if enviado:
                    if not nome.strip():
                        st.error("Informe o nome do produto.")
                    else:
                        try:
                            caminho_imagem = None
                            if imagem_enviada is not None:
                                caminho_imagem = salvar_imagem_produto(imagem_enviada)

                            atualizado = self.servico.atualizar_produto(
                                id_produto,
                                nome.strip(),
                                preco,
                                int(estoque),
                                categoria_id,
                                caminho_imagem,
                                descricao=descricao,
                            )
                            if atualizado:
                                st.success("Produto atualizado.")
                                st.rerun()
                            else:
                                st.error("Produto não encontrado.")
                        except ValueError as erro:
                            st.error(str(erro))

            with st.expander("Excluir produto"):
                id_produto = st.selectbox(
                    "Produto para excluir",
                    ids_produtos,
                    format_func=formatar_produto,
                    key="produto_excluir",
                )
                if st.button("Excluir produto", type="secondary"):
                    try:
                        if self.servico.excluir_produto(id_produto):
                            st.success("Produto excluído.")
                            st.rerun()
                        else:
                            st.error("Produto não encontrado.")
                    except ValueError as erro:
                        st.error(str(erro))


class GerenciarCupomUI:
    def __init__(self, servico=None):
        self.servico = servico or Servico()

    def exibir(self):
        st.title("Gerenciar cupons")
        cupons = self.servico.listar_cupons()

        def converter_cupom(cupom):
            return {
                "ID": cupom.id,
                "Código": cupom.codigo,
                "Desconto (R$)": f"{cupom.desconto:.2f}",
            }

        mostrar_registros(cupons, converter_cupom)

        with st.expander("Cadastrar cupom", expanded=not cupons):
            with st.form("inserir_cupom", clear_on_submit=True):
                codigo = st.text_input("Código do cupom")
                desconto = st.number_input(
                    "Desconto fixo (R$)",
                    min_value=0.01,
                    value=10.0,
                    step=1.0,
                    format="%.2f",
                )
                enviado = st.form_submit_button("Cadastrar")
            if enviado:
                try:
                    self.servico.inserir_cupom(codigo, desconto)
                    st.success("Cupom cadastrado.")
                    st.rerun()
                except ValueError as erro:
                    st.error(str(erro))

        if not cupons:
            return

        cupons_por_id = {cupom.id: cupom for cupom in cupons}

        def formatar_cupom(cupom_id):
            cupom = cupons_por_id[cupom_id]
            return f"{cupom.codigo} — R$ {cupom.desconto:.2f}"

        with st.expander("Editar cupom"):
            cupom_id = st.selectbox(
                "Cupom",
                list(cupons_por_id),
                format_func=formatar_cupom,
                key="cupom_atualizar",
            )
            cupom = cupons_por_id[cupom_id]
            with st.form("atualizar_cupom"):
                codigo = st.text_input(
                    "Código",
                    value=cupom.codigo,
                    key=f"cupom_codigo_editar_{cupom.id}",
                )
                desconto = st.number_input(
                    "Desconto fixo (R$)",
                    min_value=0.01,
                    value=float(cupom.desconto),
                    step=1.0,
                    format="%.2f",
                    key=f"cupom_desconto_editar_{cupom.id}",
                )
                enviado = st.form_submit_button("Salvar alterações")
            if enviado:
                try:
                    if self.servico.atualizar_cupom(cupom_id, codigo, desconto):
                        st.success("Cupom atualizado.")
                        st.rerun()
                    else:
                        st.error("Cupom não encontrado.")
                except ValueError as erro:
                    st.error(str(erro))

        with st.expander("Excluir cupom"):
            cupom_id = st.selectbox(
                "Cupom para excluir",
                list(cupons_por_id),
                format_func=formatar_cupom,
                key="cupom_excluir",
            )
            if st.button("Excluir cupom", type="secondary"):
                if self.servico.excluir_cupom(cupom_id):
                    st.success("Cupom excluído.")
                    st.rerun()
                else:
                    st.error("Cupom não encontrado.")


class ReajustarProdutoUI:
    def __init__(self, servico=None):
        self.servico = servico or Servico()

    def exibir(self):
        st.title("Reajustar preços dos produtos")
        produtos = self.servico.listar_produtos()
        if not produtos:
            st.info("Não há produtos cadastrados para reajustar.")
            return

        percentual = st.number_input(
            "Percentual (negativo para promoção)",
            value=0.0,
            step=1.0,
            help="Por exemplo, 10 aumenta os preços em 10%; -5 reduz em 5%.",
        )
        st.caption(f"Prévia: os preços serão multiplicados por {1 + percentual / 100:.4f}.")
        if st.button("Aplicar reajuste", type="primary"):
            try:
                atualizados = self.servico.reajustar_produtos(percentual)
                st.success(f"Reajuste aplicado a {len(atualizados)} produto(s).")
                st.rerun()
            except ValueError as erro:
                st.error(str(erro))

        st.subheader("Preços atuais")

        def converter_preco_produto(produto):
            return {
                "ID": produto.id,
                "Produto": produto.nome,
                "Preço (R$)": f"{produto.preco:.2f}",
            }

        mostrar_registros(produtos, converter_preco_produto)


class GerenciarEntregadorUI:
    def __init__(self, servico=None):
        self.servico = servico or Servico()

    def exibir(self):
        st.title("Gerenciar entregadores")
        entregadores = self.servico.listar_entregadores()

        def converter_entregador(entregador):
            return {
                "ID": entregador.id,
                "Nome": entregador.nome,
                "E-mail": entregador.email,
            }

        mostrar_registros(entregadores, converter_entregador)

        with st.expander("Inserir entregador", expanded=not entregadores):
            with st.form("inserir_entregador", clear_on_submit=True):
                nome = st.text_input("Nome do entregador")
                email = st.text_input("E-mail")
                senha = st.text_input("Senha", type="password")
                enviado = st.form_submit_button("Cadastrar")

            if enviado:
                if not nome.strip() or not email.strip() or not senha:
                    st.error("Preencha o nome, o e-mail e a senha.")
                else:
                    try:
                        self.servico.inserir_entregador(
                            nome.strip(),
                            email.strip(),
                            senha,
                        )
                        st.success("Entregador cadastrado.")
                        st.rerun()
                    except ValueError as erro:
                        st.error(str(erro))

        if not entregadores:
            return

        entregadores_por_id = {}
        ids_entregadores = []
        for entregador in entregadores:
            entregadores_por_id[entregador.id] = entregador
            ids_entregadores.append(entregador.id)

        def formatar_entregador(entregador_id):
            entregador = entregadores_por_id[entregador_id]
            return f"{entregador_id} - {entregador.nome}"

        with st.expander("Atualizar entregador"):
            entregador_id = st.selectbox(
                "Entregador",
                ids_entregadores,
                format_func=formatar_entregador,
                key="entregador_atualizar",
            )
            entregador = entregadores_por_id[entregador_id]

            with st.form("atualizar_entregador"):
                nome = st.text_input("Nome", value=entregador.nome)
                email = st.text_input("E-mail", value=entregador.email)
                nova_senha = st.text_input(
                    "Nova senha (deixe em branco para manter a atual)",
                    type="password",
                )
                enviado = st.form_submit_button("Salvar alterações")

            if enviado:
                if not nome.strip() or not email.strip():
                    st.error("Preencha o nome e o e-mail.")
                else:
                    try:
                        atualizado = self.servico.atualizar_entregador(
                            entregador_id,
                            nome.strip(),
                            email.strip(),
                            nova_senha if nova_senha else None,
                        )
                        if atualizado:
                            st.success("Entregador atualizado.")
                            st.rerun()
                        else:
                            st.error("Entregador não encontrado.")
                    except ValueError as erro:
                        st.error(str(erro))

        with st.expander("Excluir entregador"):
            entregador_id = st.selectbox(
                "Entregador para excluir",
                ids_entregadores,
                format_func=formatar_entregador,
                key="entregador_excluir",
            )

            if st.button("Excluir entregador", type="secondary"):
                try:
                    if self.servico.excluir_entregador(entregador_id):
                        st.success("Entregador excluído.")
                        st.rerun()
                    else:
                        st.error("Entregador não encontrado.")
                except ValueError as erro:
                    st.error(str(erro))


class DistribuirEntregaUI:
    def __init__(self, servico=None):
        self.servico = servico or Servico()

    def exibir(self):
        st.title("Distribuir entrega")

        entregadores = self.servico.listar_entregadores()
        if not entregadores:
            st.info("Cadastre um entregador antes de distribuir pedidos.")
            return

        pedidos_disponiveis = []
        for venda in self.servico.listar_vendas():
            if venda.situacao_entrega != Venda.PEDIDO_ENTREGUE:
                pedidos_disponiveis.append(venda)

        if not pedidos_disponiveis:
            st.info("Não há pedidos aguardando distribuição.")
            return

        pedidos_por_id = {}
        ids_pedidos = []
        for venda in pedidos_disponiveis:
            pedidos_por_id[venda.id] = venda
            ids_pedidos.append(venda.id)

        entregadores_por_id = {}
        ids_entregadores = []
        for entregador in entregadores:
            entregadores_por_id[entregador.id] = entregador
            ids_entregadores.append(entregador.id)

        def formatar_pedido(pedido_id):
            pedido = pedidos_por_id[pedido_id]
            return (
                f"Pedido {pedido.id} — {pedido.data} — "
                f"{pedido.situacao_entrega}"
            )

        def formatar_entregador(entregador_id):
            entregador = entregadores_por_id[entregador_id]
            return f"{entregador.nome} — {entregador.email}"

        pedido_id = st.selectbox(
            "Pedido",
            ids_pedidos,
            format_func=formatar_pedido,
        )
        entregador_id = st.selectbox(
            "Entregador",
            ids_entregadores,
            format_func=formatar_entregador,
        )

        if st.button("Atribuir e enviar pedido", type="primary"):
            try:
                pedido_atualizado = self.servico.distribuir_entrega(
                    pedido_id,
                    entregador_id,
                )
                st.success(
                    f"Pedido {pedido_atualizado.id} enviado para entrega."
                )
                st.rerun()
            except ValueError as erro:
                st.error(str(erro))
