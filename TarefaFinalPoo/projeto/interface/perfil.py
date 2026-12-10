import streamlit as st

from servico import Servico


class VisualizarPerfilUI:
    def __init__(self, servico=None):
        self.servico = servico or Servico()

    def exibir(self, usuario, tipo_usuario):
        st.title("Visualizar perfil")

        with st.form("atualizar_perfil"):
            nome = st.text_input("Nome", value=usuario.nome)
            email = st.text_input("E-mail", value=usuario.email)
            nova_senha = st.text_input(
                "Nova senha (deixe em branco para manter a atual)",
                type="password",
            )
            enviado = st.form_submit_button("Salvar alterações")

        if not enviado:
            return

        if not nome.strip() or not email.strip():
            st.error("Preencha o nome e o e-mail.")
            return

        senha_atualizada = nova_senha if nova_senha else None
        try:
            if tipo_usuario == "entregador":
                atualizado = self.servico.atualizar_entregador(
                    usuario.id,
                    nome.strip(),
                    email.strip(),
                    senha_atualizada,
                )
            else:
                atualizado = self.servico.atualizar_cliente(
                    usuario.id,
                    nome.strip(),
                    email.strip(),
                    senha_atualizada,
                )

            if atualizado:
                st.success("Perfil atualizado.")
                st.rerun()
            else:
                st.error("O perfil não foi encontrado.")
        except ValueError as erro:
            st.error(str(erro))
