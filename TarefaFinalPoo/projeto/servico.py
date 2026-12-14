from datetime import datetime

from dao import (
    CategoriaDAO,
    ClienteDAO,
    CupomDAO,
    EntregadorDAO,
    ProdutoDAO,
    VendaDAO,
    VendaItemDAO,
)
from modelos.categoria import Categoria
from modelos.cliente import Cliente
from modelos.cupom import Cupom
from modelos.entregador import Entregador
from modelos.produto import Produto
from modelos.venda import Venda


class Servico:
    carrinhos_ativos = {}

    def __init__(self):
        self.clientes = ClienteDAO()
        self.entregadores = EntregadorDAO()
        self.categorias = CategoriaDAO()
        self.produtos = ProdutoDAO()
        self.cupons = CupomDAO()
        self.vendas = VendaDAO()
        self.itens_venda = VendaItemDAO()

        cliente_administrador = None
        for cliente_cadastrado in self.listar_clientes():
            if cliente_cadastrado.email.casefold() == "admin":
                cliente_administrador = cliente_cadastrado
                break

        if cliente_administrador is None:
            administrador = Cliente(0, "Admin", "Admin", "1234")
            self.clientes.inserir_objeto(administrador)
        elif cliente_administrador.senha != "1234":
            self.clientes.atualizar(
                cliente_administrador.id, "Admin", "Admin", "1234"
            )

    # Clientes

    def inserir_cliente(self, nome, email, senha):
        cliente = Cliente(0, nome, email, senha)
        if self._email_ja_cadastrado(cliente.email):
            raise ValueError("Já existe um cliente com esse e-mail.")

        return self.clientes.inserir_objeto(cliente)

    cadastrar_cliente = inserir_cliente

    def autenticar(self, email, senha):
        email_normalizado = email.strip().casefold()
        if not email_normalizado or not senha:
            return None

        for cliente_cadastrado in self.listar_clientes():
            mesmo_email = cliente_cadastrado.email.casefold() == email_normalizado
            mesma_senha = cliente_cadastrado.senha == senha
            if mesmo_email and mesma_senha:
                return cliente_cadastrado

        for entregador_cadastrado in self.listar_entregadores():
            mesmo_email = entregador_cadastrado.email.casefold() == email_normalizado
            mesma_senha = entregador_cadastrado.senha == senha
            if mesmo_email and mesma_senha:
                return entregador_cadastrado

        return None

    def listar_clientes(self):
        return self.clientes.listar()

    def listar_id_cliente(self, id):
        return self.clientes.buscar(id)

    def atualizar_cliente(self, id, nome, email, senha=None):
        cliente_atual = self.listar_id_cliente(id)
        if cliente_atual is None:
            return False

        senha_atualizada = cliente_atual.senha
        if senha is not None:
            senha_atualizada = senha

        cliente_atualizado = Cliente(id, nome, email, senha_atualizada)
        email_ja_cadastrado = self._email_ja_cadastrado(
            cliente_atualizado.email,
            cliente_id_ignorado=id,
        )
        if email_ja_cadastrado:
            raise ValueError("Já existe um cliente com esse e-mail.")

        return self.clientes.atualizar(
            id,
            cliente_atualizado.nome,
            cliente_atualizado.email,
            cliente_atualizado.senha,
        )

    def excluir_cliente(self, id):
        if self.carrinhos_ativos.get(id):
            raise ValueError("O cliente possui produtos no carrinho.")

        for venda in self.listar_vendas():
            if venda.cliente_id == id:
                raise ValueError("O cliente possui vendas cadastradas.")

        self.carrinhos_ativos.pop(id, None)
        return self.clientes.excluir(id)

    def registrar_carrinho(self, cliente_id, carrinho):
        if carrinho:
            self.carrinhos_ativos[cliente_id] = set(carrinho)
        else:
            self.carrinhos_ativos.pop(cliente_id, None)

    def _email_ja_cadastrado(
        self,
        email,
        cliente_id_ignorado=None,
        entregador_id_ignorado=None,
    ):
        email_normalizado = email.casefold()

        for cliente_cadastrado in self.listar_clientes():
            mesmo_id = cliente_cadastrado.id == cliente_id_ignorado
            mesmo_email = cliente_cadastrado.email.casefold() == email_normalizado
            if not mesmo_id and mesmo_email:
                return True

        for entregador_cadastrado in self.listar_entregadores():
            mesmo_id = entregador_cadastrado.id == entregador_id_ignorado
            mesmo_email = (
                entregador_cadastrado.email.casefold() == email_normalizado
            )
            if not mesmo_id and mesmo_email:
                return True

        return False

    # Entregadores

    def inserir_entregador(self, nome, email, senha):
        entregador = Entregador(0, nome, email, senha)
        if self._email_ja_cadastrado(entregador.email):
            raise ValueError("Já existe um usuário com esse e-mail.")

        return self.entregadores.inserir_objeto(entregador)

    def listar_entregadores(self):
        return self.entregadores.listar()

    def listar_id_entregador(self, id):
        return self.entregadores.buscar(id)

    def atualizar_entregador(self, id, nome, email, senha=None):
        entregador_atual = self.listar_id_entregador(id)
        if entregador_atual is None:
            return False

        senha_atualizada = entregador_atual.senha
        if senha is not None:
            senha_atualizada = senha

        entregador_atualizado = Entregador(id, nome, email, senha_atualizada)
        email_ja_cadastrado = self._email_ja_cadastrado(
            entregador_atualizado.email,
            entregador_id_ignorado=id,
        )
        if email_ja_cadastrado:
            raise ValueError("Já existe um usuário com esse e-mail.")

        return self.entregadores.atualizar(
            id,
            entregador_atualizado.nome,
            entregador_atualizado.email,
            entregador_atualizado.senha,
        )

    def excluir_entregador(self, id):
        entregador = self.listar_id_entregador(id)
        if entregador is None:
            return False

        for venda in self.listar_vendas():
            if venda.entregador_id == id:
                raise ValueError("O entregador possui entregas cadastradas.")

        return self.entregadores.excluir(id)

    # Categorias

    def inserir_categoria(self, nome):
        categoria = Categoria(0, nome)

        for categoria_cadastrada in self.listar_categorias():
            mesma_descricao = (
                categoria_cadastrada.nome.casefold() == categoria.nome.casefold()
            )
            if mesma_descricao:
                raise ValueError("Já existe uma categoria com essa descrição.")

        return self.categorias.inserir_objeto(categoria)

    cadastrar_categoria = inserir_categoria

    def listar_categorias(self):
        return self.categorias.listar()

    def listar_id_categoria(self, id):
        return self.categorias.buscar(id)

    def atualizar_categoria(self, id, nome):
        categoria_atual = self.listar_id_categoria(id)
        if categoria_atual is None:
            return False

        categoria_atualizada = Categoria(id, nome)
        for categoria_cadastrada in self.listar_categorias():
            mesmo_id = categoria_cadastrada.id == id
            mesma_descricao = (
                categoria_cadastrada.nome.casefold()
                == categoria_atualizada.nome.casefold()
            )
            if not mesmo_id and mesma_descricao:
                raise ValueError("Já existe uma categoria com essa descrição.")

        return self.categorias.atualizar(id, categoria_atualizada.nome)

    def excluir_categoria(self, id):
        for produto in self.produtos.listar():
            if produto.categoria_id == id:
                raise ValueError("A categoria possui produtos cadastrados.")

        return self.categorias.excluir(id)

    # Produtos

    def inserir_produto(
        self,
        nome,
        preco,
        estoque,
        categoria_id,
        imagem=None,
        descricao="",
    ):
        produto = Produto(
            0,
            nome,
            preco,
            estoque,
            categoria_id,
            imagem,
            descricao,
        )
        self._validar_produto(produto.preco, produto.estoque, categoria_id)

        for produto_cadastrado in self.listar_produtos():
            mesma_descricao = (
                produto_cadastrado.nome.casefold() == produto.nome.casefold()
            )
            if mesma_descricao:
                raise ValueError("Já existe um produto com essa descrição.")

        return self.produtos.inserir_objeto(produto)

    cadastrar_produto = inserir_produto

    def listar_produtos(self):
        return self.produtos.listar()

    def listar_id_produto(self, id):
        return self.produtos.buscar(id)

    def atualizar_produto(
        self,
        id,
        nome,
        preco,
        estoque,
        categoria_id,
        imagem=None,
        descricao=None,
    ):
        produto_atual = self.listar_id_produto(id)
        if produto_atual is None:
            return False

        imagem_atualizada = produto_atual.imagem
        if imagem is not None:
            imagem_atualizada = imagem
        descricao_atualizada = produto_atual.descricao
        if descricao is not None:
            descricao_atualizada = descricao

        produto_atualizado = Produto(
            id,
            nome,
            preco,
            estoque,
            categoria_id,
            imagem_atualizada,
            descricao_atualizada,
        )
        self._validar_produto(
            produto_atualizado.preco,
            produto_atualizado.estoque,
            categoria_id,
        )

        for produto_cadastrado in self.listar_produtos():
            mesmo_id = produto_cadastrado.id == id
            mesma_descricao = (
                produto_cadastrado.nome.casefold()
                == produto_atualizado.nome.casefold()
            )
            if not mesmo_id and mesma_descricao:
                raise ValueError("Já existe um produto com essa descrição.")

        return self.produtos.atualizar(
            id,
            produto_atualizado.nome,
            produto_atualizado.preco,
            produto_atualizado.estoque,
            produto_atualizado.categoria_id,
            produto_atualizado.imagem,
            produto_atualizado.descricao,
        )

    def excluir_produto(self, id):
        for produtos_no_carrinho in self.carrinhos_ativos.values():
            if id in produtos_no_carrinho:
                raise ValueError("O produto está incluído em um carrinho.")

        for item_venda in self.itens_venda.listar():
            if item_venda.produto_id == id:
                raise ValueError("O produto possui vendas cadastradas.")

        return self.produtos.excluir(id)

    def reajustar_produtos(self, percentual):
        percentual = float(percentual)
        if percentual == 0:
            raise ValueError("O percentual de reajuste não pode ser zero.")
        if percentual <= -100:
            raise ValueError("O percentual não pode reduzir o preço a zero ou menos.")

        fator_reajuste = 1 + percentual / 100
        for produto in self.produtos.listar():
            novo_preco = round(produto.preco * fator_reajuste, 2)
            self.produtos.atualizar(
                produto.id,
                produto.nome,
                novo_preco,
                produto.estoque,
                produto.categoria_id,
                produto.imagem,
                produto.descricao,
            )

        return self.produtos.listar()

    def ajustar_estoque(self, produto_id, quantidade):
        produto = self.listar_id_produto(produto_id)
        if produto is None:
            raise ValueError("Produto não encontrado.")

        novo_estoque = produto.estoque + quantidade
        if novo_estoque < 0:
            raise ValueError("Estoque não pode ficar negativo.")

        return self.atualizar_produto(
            produto.id,
            produto.nome,
            produto.preco,
            novo_estoque,
            produto.categoria_id,
        )

    def _validar_produto(self, preco, estoque, categoria_id):
        if self.listar_id_categoria(categoria_id) is None:
            raise ValueError("Categoria não encontrada.")
        if preco < 0 or estoque < 0:
            raise ValueError("Preço e estoque devem ser positivos.")

    # Cupons

    def inserir_cupom(self, codigo, desconto):
        cupom = Cupom(0, codigo, desconto)
        if cupom.desconto <= 0:
            raise ValueError("O desconto deve ser maior que zero.")

        for cupom_cadastrado in self.listar_cupons():
            if cupom_cadastrado.codigo.casefold() == cupom.codigo.casefold():
                raise ValueError("Já existe um cupom com esse código.")

        return self.cupons.inserir_objeto(cupom)

    cadastrar_cupom = inserir_cupom

    def listar_cupons(self):
        return self.cupons.listar()

    def listar_id_cupom(self, cupom_id):
        return self.cupons.buscar(cupom_id)

    def atualizar_cupom(self, cupom_id, codigo, desconto):
        if self.listar_id_cupom(cupom_id) is None:
            return False

        cupom_atualizado = Cupom(cupom_id, codigo, desconto)
        if cupom_atualizado.desconto <= 0:
            raise ValueError("O desconto deve ser maior que zero.")

        for cupom_cadastrado in self.listar_cupons():
            mesmo_id = cupom_cadastrado.id == cupom_id
            mesmo_codigo = (
                cupom_cadastrado.codigo.casefold()
                == cupom_atualizado.codigo.casefold()
            )
            if not mesmo_id and mesmo_codigo:
                raise ValueError("Já existe um cupom com esse código.")

        return self.cupons.atualizar(
            cupom_id,
            cupom_atualizado.codigo,
            cupom_atualizado.desconto,
        )

    def excluir_cupom(self, cupom_id):
        return self.cupons.excluir(cupom_id)

    def validar_cupom(self, codigo, total):
        if not isinstance(codigo, str) or not codigo.strip():
            raise ValueError("Informe o código do cupom.")

        total = round(float(total), 2)
        if total < 0:
            raise ValueError("O total da compra não pode ser negativo.")

        codigo_normalizado = codigo.strip().casefold()
        for cupom in self.listar_cupons():
            if cupom.codigo.casefold() == codigo_normalizado:
                return cupom, min(cupom.desconto, total)

        raise ValueError("Cupom não encontrado ou indisponível.")

    # Vendas

    def comprar_carrinho(self, cliente_id, carrinho, cupom_codigo=None):
        cliente = self.listar_id_cliente(cliente_id)
        if cliente is None:
            raise ValueError("Cliente não encontrado.")
        if not carrinho:
            raise ValueError("O carrinho está vazio.")

        itens_para_venda = []
        for produto_id, quantidade in carrinho.items():
            produto = self.listar_id_produto(produto_id)
            if produto is None:
                raise ValueError(f"Produto {produto_id} não encontrado.")
            if produto.estoque < 0:
                raise ValueError(f"O produto {produto.nome} está com estoque negativo.")
            if (
                isinstance(quantidade, bool)
                or not isinstance(quantidade, int)
                or quantidade < 1
            ):
                raise ValueError(
                    "A quantidade dos produtos deve ser um número positivo."
                )
            if quantidade > produto.estoque:
                raise ValueError(f"Estoque insuficiente para {produto.nome}.")

            itens_para_venda.append((produto, quantidade))

        total = 0
        for produto, quantidade in itens_para_venda:
            total += produto.preco * quantidade
        total = round(total, 2)

        codigo_cupom = None
        desconto = 0.0
        if cupom_codigo is not None and not isinstance(cupom_codigo, str):
            raise ValueError("O código do cupom deve ser um texto.")
        if cupom_codigo is not None and cupom_codigo.strip():
            cupom, desconto = self.validar_cupom(cupom_codigo, total)
            codigo_cupom = cupom.codigo

        total_final = round(max(0.0, total - desconto), 2)
        data_venda = datetime.now().strftime("%d/%m/%Y %H:%M")
        venda = self.vendas.inserir(
            cliente_id,
            data_venda,
            total_final,
            None,
            Venda.PEDIDO_REALIZADO,
            codigo_cupom,
            desconto,
        )

        for produto, quantidade in itens_para_venda:
            self.itens_venda.inserir(
                venda.id, produto.id, quantidade, produto.preco
            )
            novo_estoque = produto.estoque - quantidade
            self.produtos.atualizar(
                produto.id,
                produto.nome,
                produto.preco,
                novo_estoque,
                produto.categoria_id,
                produto.imagem,
                produto.descricao,
            )

        return venda

    def listar_vendas(self):
        return self.vendas.listar()

    def listar_id_venda(self, venda_id):
        return self.vendas.buscar(venda_id)

    def distribuir_entrega(self, venda_id, entregador_id):
        venda = self.vendas.buscar(venda_id)
        if venda is None:
            raise ValueError("Pedido não encontrado.")

        entregador = self.listar_id_entregador(entregador_id)
        if entregador is None:
            raise ValueError("Entregador não encontrado.")

        if venda.situacao_entrega == Venda.PEDIDO_ENTREGUE:
            raise ValueError("Este pedido já foi entregue.")

        self.vendas.atualizar(
            venda.id,
            venda.cliente_id,
            venda.data,
            venda.total,
            entregador.id,
            Venda.PEDIDO_ENVIADO,
            venda.cupom_codigo,
            venda.desconto,
        )
        return self.vendas.buscar(venda.id)

    def confirmar_entrega(self, venda_id, entregador_id):
        venda = self.vendas.buscar(venda_id)
        if venda is None:
            raise ValueError("Pedido não encontrado.")

        if venda.entregador_id != entregador_id:
            raise ValueError("Este pedido não está atribuído a você.")

        if venda.situacao_entrega != Venda.PEDIDO_ENVIADO:
            raise ValueError("Somente pedidos enviados podem ser confirmados.")

        self.vendas.atualizar(
            venda.id,
            venda.cliente_id,
            venda.data,
            venda.total,
            venda.entregador_id,
            Venda.PEDIDO_ENTREGUE,
            venda.cupom_codigo,
            venda.desconto,
        )
        return self.vendas.buscar(venda.id)

    def listar_entregas_entregador(self, entregador_id):
        entregas = []
        for venda in self.listar_vendas():
            if venda.entregador_id == entregador_id:
                entregas.append(venda)
        return entregas

    # Relatórios

    def listar_compras_cliente(self, cliente_id):
        compras_cliente = []
        for venda in self.listar_vendas():
            if venda.cliente_id == cliente_id:
                compras_cliente.append(venda)
        return compras_cliente

    def listar_itens_venda(self, venda_id):
        itens_venda = []
        for item_venda in self.itens_venda.listar():
            if item_venda.venda_id == venda_id:
                itens_venda.append(item_venda)
        return itens_venda
