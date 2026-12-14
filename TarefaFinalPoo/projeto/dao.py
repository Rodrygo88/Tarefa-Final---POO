import json
from pathlib import Path

from modelos.categoria import Categoria
from modelos.cliente import Cliente
from modelos.cupom import Cupom
from modelos.entregador import Entregador
from modelos.produto import Produto
from modelos.venda import Venda
from modelos.venda_item import VendaItem


class DAO:
    classe = None
    arquivo = None

    def __init__(self, caminho=None):
        self.caminho = Path(caminho) if caminho else Path(__file__).parent / "dados" / self.arquivo
        self.dados = {}
        self.proximo_id = 1
        self.abrir()

    def inserir(self, *valores):
        objeto = self.classe(self.proximo_id, *valores)
        return self.inserir_objeto(objeto)

    def inserir_objeto(self, objeto):
        objeto.id = self.proximo_id
        self.dados[self.proximo_id] = objeto
        self.proximo_id += 1
        self.salvar()
        return objeto

    def listar(self):
        return list(self.dados.values())

    def buscar(self, id):
        return self.dados.get(id)

    listar_id = buscar

    def atualizar(self, id, *valores):
        if id not in self.dados:
            return False
        self.dados[id] = self.classe(id, *valores)
        self.salvar()
        return True

    def excluir(self, id):
        removido = self.dados.pop(id, None) is not None
        if removido:
            self.salvar()
        return removido

    def abrir(self):
        if not self.caminho.exists():
            return

        try:
            with self.caminho.open("r", encoding="utf-8") as arquivo:
                registros = json.load(arquivo)
            if not isinstance(registros, list):
                raise ValueError("O arquivo deve conter uma lista JSON.")

            dados_carregados = {}
            precisa_atualizar_arquivo = False
            for registro in registros:
                registro_id = registro["id"]
                objeto = self.classe.de_dicionario(registro)
                dados_carregados[registro_id] = objeto
                if objeto.to_dict() != registro:
                    precisa_atualizar_arquivo = True

            if dados_carregados:
                maior_id = max(dados_carregados)
            else:
                maior_id = 0

            self.dados = dados_carregados
            self.proximo_id = maior_id + 1
            if precisa_atualizar_arquivo:
                self.salvar()
        except (json.JSONDecodeError, KeyError, TypeError) as erro:
            raise ValueError(f"Não foi possível ler {self.caminho}: {erro}") from erro

    def salvar(self):
        self.caminho.parent.mkdir(parents=True, exist_ok=True)
        temporario = self.caminho.with_suffix(self.caminho.suffix + ".tmp")
        with temporario.open("w", encoding="utf-8") as arquivo:
            registros = []
            for objeto in self.listar():
                registros.append(objeto.to_dict())

            json.dump(
                registros,
                arquivo,
                ensure_ascii=False,
                indent=2,
            )
        temporario.replace(self.caminho)

    Inserir = inserir
    Listar = listar
    Listar_Id = listar_id
    Atualizar = atualizar
    Excluir = excluir
    Abrir = abrir
    Salvar = salvar


class ClienteDAO(DAO):
    classe = Cliente
    arquivo = "clientes.json"


class EntregadorDAO(DAO):
    classe = Entregador
    arquivo = "entregadores.json"


class CategoriaDAO(DAO):
    classe = Categoria
    arquivo = "categorias.json"


class ProdutoDAO(DAO):
    classe = Produto
    arquivo = "produtos.json"


class CupomDAO(DAO):
    classe = Cupom
    arquivo = "cupons.json"


class VendaDAO(DAO):
    classe = Venda
    arquivo = "vendas.json"


class VendaItemDAO(DAO):
    classe = VendaItem
    arquivo = "venda_itens.json"
