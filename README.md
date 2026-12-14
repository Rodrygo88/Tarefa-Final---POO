# Sistema de Comércio Eletrônico

Loja virtual desenvolvida em Python com Streamlit. Clientes compram produtos e podem aplicar cupons de desconto, administradores gerenciam o catálogo e os cupons, e entregadores atualizam o andamento dos pedidos. Os dados são armazenados em arquivos JSON locais.

## Funcionalidades

- **Cliente:** criar conta, consultar produtos, descrições e estoque, comprar pelo carrinho com cupons de desconto, acompanhar pedidos e atualizar o perfil.
- **Administrador:** gerenciar clientes, entregadores, categorias, produtos e cupons; enviar imagens de produtos; reajustar preços; consultar vendas e distribuir pedidos para entrega.
- **Entregador:** consultar pedidos atribuídos, confirmar entregas e atualizar o perfil.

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
| Cliente de demonstração | `cliente.teste@loja.com` | `teste123` |
| Entregador de demonstração | `entregador.teste@loja.com` | `teste123` |

Ao iniciar o serviço, a senha administrativa é redefinida para `1234`. Clientes e entregadores podem criar suas próprias contas pela tela inicial.

Os dados de demonstração incluem produtos em três categorias, três cupons (`BEMVINDO10`, `DESCONTO25` e `DESCONTO100`) e pedidos entregues, enviados e aguardando distribuição. O cupom `DESCONTO100` demonstra que o desconto é limitado ao valor da compra.

O cliente conclui a compra pelo carrinho; antes de confirmar, pode informar um cupom e visualizar o valor original, o desconto e o total final. O sistema registra os itens, o código do cupom, o desconto e o total da venda, e atualiza o estoque. Depois, o administrador atribui o pedido a um entregador, que confirma a entrega.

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
        CUPONS([Gerenciar cupons])
        CLIENTES([Gerenciar clientes])
        ENTREGADORES([Gerenciar entregadores])
        CATEGORIAS([Gerenciar categorias])
        PRODUTOS([Gerenciar produtos e estoque])
        REAJUSTE([Reajustar preços])
        VENDAS([Consultar vendas])
        DISTRIBUIR([Atribuir pedido para entrega])
        ENTREGAS([Consultar entregas atribuídas])
        CONFIRMAR([Confirmar entrega])
    end

    VIS --> LOGIN
    VIS --> CADASTRO
    CLI --> LOGIN
    CLI --> PERFIL
    CLI --> CATALOGO
    CLI --> CARRINHO
    CLI --> COMPRA
    CLI --> PEDIDOS
    ADM --> LOGIN
    ADM --> CLIENTES
    ADM --> ENTREGADORES
    ADM --> CATEGORIAS
    ADM --> PRODUTOS
    ADM --> CUPONS
    ADM --> REAJUSTE
    ADM --> VENDAS
    ADM --> DISTRIBUIR
    ENT --> LOGIN
    ENT --> PERFIL
    ENT --> ENTREGAS
    ENT --> CONFIRMAR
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
        +str descricao
    }
    class Venda {
        +int id
        +int cliente_id
        +str data
        +float total_final
        +int entregador_id
        +str situacao_entrega
        +str cupom_codigo
        +float desconto
    }
    class Cupom {
        +int id
        +str codigo
        +float desconto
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
    Venda ..> Cupom : valida o código e salva uma cópia do desconto
```

O administrador é armazenado como um registro de `Cliente`. A imagem e a descrição do produto, o cupom e o entregador da venda são opcionais. O subtotal de `VendaItem` é calculado pela quantidade multiplicada pelo preço unitário.

## Dados e estrutura

Os registros são salvos em `projeto/dados/`. Imagens de produtos ficam em `projeto/dados/imagens/`.

| Arquivo | Conteúdo |
| --- | --- |
| `clientes.json` | Clientes e conta administrativa |
| `entregadores.json` | Entregadores |
| `categorias.json` | Categorias de produtos |
| `produtos.json` | Produtos, descrições, estoque e imagens |
| `cupons.json` | Códigos de cupom e valores fixos de desconto |
| `vendas.json` | Pedidos, total final, cupom, desconto, entregador e situação |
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
