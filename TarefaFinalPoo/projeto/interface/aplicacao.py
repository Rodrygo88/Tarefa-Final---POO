import streamlit as st

from modelos.entregador import Entregador
from servico import Servico

from .administracao import (
    DistribuirEntregaUI,
    GerenciarCategoriaUI,
    GerenciarClienteUI,
    GerenciarEntregadorUI,
    GerenciarProdutoUI,
    ReajustarProdutoUI,
)
from .componentes import exibir_avaliacao_entregador, exibir_vendas
from .entregas import VisualizarEntregasUI
from .loja import CarrinhoUI, ListarProdutosUI
from .perfil import VisualizarPerfilUI


class AplicacaoUI:
    def __init__(self, servico=None):
        self.servico = servico or Servico()

    def main(self):
        st.set_page_config(
            page_title="Comércio Eletrônico",
            page_icon="🛒",
            layout="wide",
        )
        st.sidebar.title("Sistema de comércio")

        tipo_usuario = st.session_state.get("tipo_usuario")
        usuario_id = st.session_state.get("usuario_id")
        usuario = self._buscar_usuario(tipo_usuario, usuario_id)

        if usuario is None:
            self._exibir_acesso()
            return

        self._exibir_menu_usuario(usuario, tipo_usuario)

    def _buscar_usuario(self, tipo_usuario, usuario_id):
        if usuario_id is None:
            return None

        if tipo_usuario == "entregador":
            return self.servico.listar_id_entregador(usuario_id)

        if tipo_usuario in ("cliente", "administrador"):
            return self.servico.listar_id_cliente(usuario_id)

        return None

    def _exibir_menu_usuario(self, usuario, tipo_usuario):
        nomes_tipos = {
            "administrador": "Admin",
            "cliente": "Cliente",
            "entregador": "Entregador",
        }
        st.sidebar.write(f"{usuario.nome} ({nomes_tipos[tipo_usuario]})")

        if st.sidebar.button("Sair do sistema"):
            if tipo_usuario == "cliente":
                self.servico.registrar_carrinho(usuario.id, {})

            st.session_state.pop("tipo_usuario", None)
            st.session_state.pop("usuario_id", None)
            st.session_state.pop("carrinho", None)
            st.rerun()

        if tipo_usuario == "administrador":
            paginas = {
                "Gerenciar clientes": "clientes",
                "Gerenciar entregadores": "entregadores",
                "Gerenciar categorias": "categorias",
                "Gerenciar produtos": "produtos",
                "Reajustar preços": "reajuste",
                "Distribuir entrega": "distribuir_entrega",
                "Listar as vendas": "vendas",
            }
        elif tipo_usuario == "entregador":
            paginas = {
                "Visualizar minhas entregas": "entregas",
                "Visualizar perfil": "perfil",
            }
        else:
            st.session_state.setdefault("carrinho", {})
            self.servico.registrar_carrinho(
                usuario.id,
                st.session_state["carrinho"],
            )
            paginas = {
                "Listar produtos": "produtos_loja",
                "Visualizar o carrinho": "carrinho",
                "Listar minhas compras": "compras",
                "Visualizar perfil": "perfil",
            }

        destino = st.sidebar.radio("Menu", list(paginas))
        self._exibir_pagina(paginas[destino], usuario, tipo_usuario)

    def _exibir_acesso(self):
        cliente_id_antigo = st.session_state.get("cliente_id")
        if cliente_id_antigo is not None:
            self.servico.registrar_carrinho(cliente_id_antigo, {})

        st.session_state.pop("tipo_usuario", None)
        st.session_state.pop("usuario_id", None)
        st.session_state.pop("cliente_id", None)
        st.session_state.pop("carrinho", None)

        paginas = {
            "Entrar no sistema": "entrar",
            "Abrir conta": "conta",
        }
        destino = st.sidebar.radio("Menu", list(paginas))

        if paginas[destino] == "entrar":
            self._entrar()
        else:
            self._abrir_conta()

    def _exibir_pagina(self, destino, usuario, tipo_usuario):
        if destino == "clientes":
            GerenciarClienteUI(self.servico).exibir()
        elif destino == "entregadores":
            GerenciarEntregadorUI(self.servico).exibir()
        elif destino == "categorias":
            GerenciarCategoriaUI(self.servico).exibir()
        elif destino == "produtos":
            GerenciarProdutoUI(self.servico).exibir()
        elif destino == "reajuste":
            ReajustarProdutoUI(self.servico).exibir()
        elif destino == "distribuir_entrega":
            DistribuirEntregaUI(self.servico).exibir()
        elif destino == "vendas":
            vendas = self.servico.listar_vendas()
            exibir_vendas(self.servico, vendas, administrador=True)
        elif destino == "produtos_loja":
            ListarProdutosUI(self.servico).exibir()
        elif destino == "carrinho":
            CarrinhoUI(self.servico).exibir(usuario)
        elif destino == "compras":
            compras = self.servico.listar_compras_cliente(usuario.id)
            venda_id = exibir_vendas(self.servico, compras)
            if venda_id is not None:
                exibir_avaliacao_entregador(
                    self.servico,
                    venda_id,
                    usuario.id,
                )
        elif destino == "entregas":
            VisualizarEntregasUI(self.servico).exibir(usuario)
        elif destino == "perfil":
            VisualizarPerfilUI(self.servico).exibir(usuario, tipo_usuario)

    def _entrar(self):
        st.title("Entrar no sistema")

        with st.form("entrar"):
            email = st.text_input("E-mail")
            senha = st.text_input("Senha", type="password")
            enviado = st.form_submit_button("Entrar")

        if not enviado:
            return

        usuario = self.servico.autenticar(email, senha)
        if usuario is None:
            st.error("E-mail ou senha inválidos.")
            return

        if isinstance(usuario, Entregador):
            tipo_usuario = "entregador"
        elif usuario.email.casefold() == "admin":
            tipo_usuario = "administrador"
        else:
            tipo_usuario = "cliente"

        st.session_state["tipo_usuario"] = tipo_usuario
        st.session_state["usuario_id"] = usuario.id
        st.rerun()

    def _abrir_conta(self):
        st.title("Abrir conta")

        with st.form("abrir_conta"):
            tipo_conta = st.radio(
                "Tipo de conta",
                ["Cliente", "Entregador"],
                horizontal=True,
            )
            nome = st.text_input("Nome")
            email = st.text_input("E-mail")
            senha = st.text_input("Senha", type="password")
            enviado = st.form_submit_button("Cadastrar")

        if not enviado:
            return

        if not nome.strip() or not email.strip() or not senha:
            st.error("Preencha o nome, o e-mail e a senha.")
            return

        try:
            if tipo_conta == "Entregador":
                self.servico.inserir_entregador(
                    nome.strip(),
                    email.strip(),
                    senha,
                )
                st.success("Cadastro de entregador concluído. Entre no sistema.")
            else:
                self.servico.inserir_cliente(
                    nome.strip(),
                    email.strip(),
                    senha,
                )
                st.success("Conta cadastrada. Entre no sistema para continuar.")
        except ValueError as erro:
            st.error(str(erro))
