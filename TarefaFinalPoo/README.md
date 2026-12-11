# Sistema de Comércio Eletrônico

Loja virtual desenvolvida em Python com Streamlit. Clientes compram produtos, administradores gerenciam o catálogo e entregadores atualizam o andamento dos pedidos. Os dados são armazenados em arquivos JSON locais.

## Funcionalidades

- **Cliente:** criar conta, consultar produtos e estoque, comprar pelo carrinho, acompanhar pedidos, avaliar entregas e atualizar o perfil.
- **Administrador:** gerenciar clientes, entregadores, categorias e produtos; enviar imagens de produtos; reajustar preços; consultar vendas e distribuir pedidos para entrega.
- **Entregador:** consultar pedidos atribuídos, confirmar entregas, ver a média das avaliações e atualizar o perfil.

## Executar

É necessário ter Python instalado. No terminal, acesse a pasta `projeto`:

### Windows (PowerShell)

```powershell
cd projeto
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m streamlit run main.py
```

Se `py` não estiver disponível, use `python` para criar o ambiente virtual.

### macOS ou Linux

```bash
cd projeto
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m streamlit run main.py
```

Abra o endereço exibido pelo Streamlit, normalmente <http://localhost:8501>. Para encerrar, pressione `Ctrl+C`.

## Acesso e fluxo de pedidos

O sistema cria a conta administrativa automaticamente:

| Perfil | E-mail | Senha |
| --- | --- | --- |
| Administrador | `Admin` | `1234` |

Ao iniciar o serviço, a senha administrativa é redefinida para `1234`. Clientes e entregadores podem criar suas próprias contas pela tela inicial.

O cliente conclui a compra pelo carrinho; o sistema registra os itens e preços da compra e atualiza o estoque. Depois, o administrador atribui o pedido a um entregador, que confirma a entrega. O cliente pode avaliar pedidos entregues.

## Diagramas

### Casos de uso

```mermaid
flowchart LR
    VIS[Visitante]
    CLI[Cliente]
    ADM[Administrador]
    ENT[Entregador]

    subgraph SISTEMA["Sistema de comércio eletrônico"]
        LOGIN([Fazer login])
        CADASTRO([Criar conta de cliente ou entregador])
        PERFIL([Atualizar perfil])
        CATALOGO([Consultar catálogo e estoque])
        CARRINHO([Montar carrinho])
        COMPRA([Finalizar compra])
        PEDIDOS([Consultar pedidos e itens])
        AVALIAR([Avaliar pedido entregue])
        CLIENTES([Gerenciar clientes])
        ENTREGADORES([Gerenciar entregadores])
        CATEGORIAS([Gerenciar categorias])
        PRODUTOS([Gerenciar produtos e estoque])
        REAJUSTE([Reajustar preços])
        VENDAS([Consultar vendas])
        DISTRIBUIR([Atribuir pedido para entrega])
        ENTREGAS([Consultar entregas atribuídas])
        CONFIRMAR([Confirmar entrega])
        MEDIA([Consultar média de avaliações])
    end

    VIS --> LOGIN
    VIS --> CADASTRO
    CLI --> LOGIN
    CLI --> PERFIL
    CLI --> CATALOGO
    CLI --> CARRINHO
    CLI --> COMPRA
    CLI --> PEDIDOS
    CLI --> AVALIAR
    ADM --> LOGIN
    ADM --> CLIENTES
    ADM --> ENTREGADORES
    ADM --> CATEGORIAS
    ADM --> PRODUTOS
    ADM --> REAJUSTE
    ADM --> VENDAS
    ADM --> DISTRIBUIR
    ENT --> LOGIN
    ENT --> PERFIL
    ENT --> ENTREGAS
    ENT --> CONFIRMAR
    ENT --> MEDIA
```

### Diagrama de classes de domínio

```mermaid
classDiagram
    class Cliente {
        +int id
        +str nome
        +str email
        +str senha
    }
    class Entregador {
        +int id
        +str nome
        +str email
        +str senha
    }
    class Categoria {
        +int id
        +str nome
    }
    class Produto {
        +int id
        +str nome
        +float preco
        +int estoque
        +int categoria_id
        +str imagem
    }
    class Venda {
        +int id
        +int cliente_id
        +str data
        +float total
        +int entregador_id
        +str situacao_entrega
        +int nota_entregador
    }
    class VendaItem {
        +int id
        +int venda_id
        +int produto_id
        +int quantidade
        +float preco_unitario
    }

    Cliente "1" --> "0..*" Venda : realiza
    Entregador "0..1" --> "0..*" Venda : atende
    Categoria "1" --> "0..*" Produto : classifica
    Venda "1" *-- "1..*" VendaItem : contem
    Produto "1" --> "0..*" VendaItem : aparece em
```

O administrador é armazenado como um registro de `Cliente`. A imagem do produto, o entregador da venda e a avaliação são opcionais. O subtotal de `VendaItem` é calculado pela quantidade multiplicada pelo preço unitário.
## Dados e estrutura

Os registros são salvos em `projeto/dados/`. Imagens de produtos ficam em `projeto/dados/imagens/`.

| Arquivo | Conteúdo |
| --- | --- |
| `clientes.json` | Clientes e conta administrativa |
| `entregadores.json` | Entregadores |
| `categorias.json` | Categorias de produtos |
| `produtos.json` | Produtos, estoque e imagens |
| `vendas.json` | Pedidos, entregadores, situação e avaliações |
| `venda_itens.json` | Itens, quantidades e preços registrados na compra |

```text
projeto/
├── main.py
├── servico.py
├── dao.py
├── interface/   # Telas Streamlit
├── modelos/     # Entidades do domínio
└── dados/       # Arquivos JSON e imagens
```

O carrinho fica na sessão atual e não é salvo nos arquivos JSON. O projeto não integra pagamento externo. Os dados locais incluem senhas em texto simples; use dados de demonstração e mantenha cópias de segurança.
