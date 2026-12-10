# Sistema de Comércio Eletrônico

Aplicação web de uma loja virtual feita em Python e Streamlit. O sistema separa as funções de cliente, administrador e entregador, registra compras e acompanha o estado das entregas. Os dados são mantidos localmente em arquivos JSON.

## Conteúdo

- [Funcionalidades](#funcionalidades)
- [Como executar](#como-executar)
- [Como usar](#como-usar)
- [Funcionamento interno e dados](#funcionamento-interno-e-dados)
- [Diagrama de casos de uso](#diagrama-de-casos-de-uso)
- [Diagrama de classes do domínio](#diagrama-de-classes-do-domínio)
- [Estrutura do projeto](#estrutura-do-projeto)
- [Observações da implementação](#observações-da-implementação)

## Funcionalidades

### Cliente

- Criar conta e entrar no sistema.
- Consultar produtos, preços, estoque, categorias e imagens.
- Montar um carrinho e concluir a compra, desde que haja estoque suficiente.
- Consultar compras anteriores e os itens de cada pedido.
- Avaliar de 1 a 5 estrelas o entregador de um pedido que já foi entregue.
- Atualizar os dados do perfil.

### Administrador

- Cadastrar, consultar, atualizar e excluir clientes, entregadores, categorias e produtos, respeitando as dependências entre registros.
- Enviar imagem PNG ou JPG ao cadastrar um produto e, se desejado, substituir a imagem ao editá-lo.
- Ajustar o preço de todos os produtos por percentual. Percentuais negativos reduzem os preços.
- Consultar vendas, itens, clientes, entregadores e situação da entrega.
- Atribuir um pedido a um entregador e enviá-lo para entrega.

### Entregador

- Consultar os pedidos atribuídos a si e seus respectivos itens.
- Confirmar a entrega de um pedido enviado.
- Consultar a própria nota média e atualizar os dados do perfil.

## Como executar

É necessário ter Python instalado. Os comandos abaixo devem ser executados dentro da pasta `projeto`, onde está o `requirements.txt`.

### Windows (PowerShell)

```powershell
cd projeto
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m streamlit run main.py
```

Se o comando `py` não estiver disponível, use `python` para criar o ambiente virtual.

### macOS ou Linux

```bash
cd projeto
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m streamlit run main.py
```

O Streamlit informa no terminal o endereço local da aplicação, normalmente <http://localhost:8501>. Para encerrar, pressione `Ctrl+C` no terminal.

## Como usar

### Entrar e criar uma conta

Na tela inicial, escolha **Entrar no sistema** ou **Abrir conta**. O cadastro permite escolher entre **Cliente** e **Entregador**; depois do cadastro, entre com o e-mail e a senha criados. O e-mail deve ser único entre clientes e entregadores, sem distinção entre maiúsculas e minúsculas.

O administrador é criado automaticamente pelo serviço quando a aplicação inicia e não é uma opção de cadastro público:

| Perfil | E-mail | Senha |
| --- | --- | --- |
| Administrador | `Admin` | `1234` |

Se a senha do administrador for alterada, ela volta para `1234` quando uma nova instância de `Servico` é criada. O e-mail `Admin` também identifica o perfil administrativo; mantenha esse e-mail para preservar o acesso ao menu de administração.

### Fluxo de compra

1. Entre como cliente e abra **Listar produtos**.
2. Escolha um produto disponível, informe a quantidade e adicione-o ao carrinho. O sistema impede que a quantidade ultrapasse o estoque.
3. Em **Visualizar o carrinho**, confira os itens e o total e selecione **Comprar o carrinho**.
4. A compra cria uma venda com situação **Pedido realizado**, grava os itens e seus preços unitários e desconta as quantidades do estoque.
5. Em **Listar minhas compras**, consulte o pedido. Depois que o entregador confirmar a entrega, essa tela permite registrar ou alterar a avaliação de 1 a 5 estrelas.

O carrinho é temporário: fica na sessão atual do Streamlit, não é gravado nos arquivos JSON e é limpo ao sair do sistema.

### Fluxo de entrega

1. O administrador abre **Distribuir entrega**, escolhe um pedido ainda não entregue e um entregador e seleciona **Atribuir e enviar pedido**. A situação muda para **Pedido enviado**.
2. O entregador entra em **Visualizar minhas entregas**, seleciona o pedido e confirma a entrega. A situação muda para **Pedido entregue**.
3. O cliente pode então avaliar a entrega. A nota média do entregador aparece para o próprio entregador e na área administrativa.

### Administração do catálogo

Cadastre uma categoria antes de cadastrar produtos. Na inclusão de produto, a interface exige uma imagem PNG ou JPG; ao editar, a imagem pode ser mantida ou substituída. O estoque pode ser alterado na edição do produto. O menu **Reajustar preços** aplica o percentual informado aos preços atuais.

## Funcionamento interno e dados

A interface Streamlit (`interface/`) chama as regras da aplicação em `Servico` (`servico.py`). O serviço valida operações e coordena os modelos de domínio (`modelos/`) e os DAOs (`dao.py`). Cada DAO carrega e grava a coleção correspondente em `dados/*.json`, gerando IDs sequenciais. Ao gravar, o DAO escreve primeiro um arquivo temporário e depois o substitui pelo arquivo de dados.

| Arquivo | Registros armazenados |
| --- | --- |
| `dados/clientes.json` | Clientes e conta administrativa |
| `dados/entregadores.json` | Entregadores |
| `dados/categorias.json` | Categorias de produto |
| `dados/produtos.json` | Produtos, estoque, categoria e caminho da imagem |
| `dados/vendas.json` | Comprador, data, total, entregador, situação e avaliação |
| `dados/venda_itens.json` | Produtos, quantidades e preço unitário de cada venda |
| `dados/imagens/` | Imagens dos produtos enviadas pela administração |

O preço unitário fica registrado no item da venda, preservando o valor praticado no momento da compra mesmo se o produto for reajustado depois. O carrinho não é uma entidade persistente.

## Diagrama de casos de uso

Os atores aparecem fora do limite do sistema; os nós ovais representam os casos de uso. O visitante pode criar conta de cliente ou entregador. O administrador é uma conta inicial do sistema.

```mermaid
flowchart LR
    VIS[Visitante]
    CLI[Cliente]
    ADM[Administrador]
    ENT[Entregador]

    subgraph SISTEMA["Sistema de comércio eletrônico"]
        LOGIN([Entrar no sistema])
        CADASTRO([Criar conta de cliente ou entregador])
        PERFIL([Atualizar perfil])
        CATALOGO([Consultar catálogo e estoque])
        CARRINHO([Montar carrinho])
        COMPRA([Concluir compra])
        HISTORICO([Consultar compras e itens])
        AVALIAR([Avaliar entregador após entrega])
        ENTREGAS([Consultar entregas atribuídas])
        CONFIRMAR([Confirmar entrega])
        CRUD_CLIENTES([Manter clientes])
        CRUD_ENTREGADORES([Manter entregadores])
        CRUD_CATEGORIAS([Manter categorias])
        CRUD_PRODUTOS([Manter produtos e estoque])
        REAJUSTE([Reajustar preços])
        VENDAS([Consultar vendas])
        DISTRIBUIR([Atribuir pedido e enviar para entrega])
    end

    VIS --> LOGIN
    VIS --> CADASTRO
    CLI --> LOGIN
    CLI --> PERFIL
    CLI --> CATALOGO
    CLI --> CARRINHO
    CLI --> COMPRA
    CLI --> HISTORICO
    CLI --> AVALIAR
    ADM --> LOGIN
    ADM --> CRUD_CLIENTES
    ADM --> CRUD_ENTREGADORES
    ADM --> CRUD_CATEGORIAS
    ADM --> CRUD_PRODUTOS
    ADM --> REAJUSTE
    ADM --> VENDAS
    ADM --> DISTRIBUIR
    ENT --> LOGIN
    ENT --> PERFIL
    ENT --> ENTREGAS
    ENT --> CONFIRMAR
```

## Diagrama de classes do domínio

As associações mostram as referências mantidas pelos IDs. Uma venda pode ainda não ter entregador atribuído; depois de atribuída, cada venda referencia um entregador. Uma compra válida contém ao menos um item.

```mermaid
classDiagram
    direction LR

    class Cliente {
        +int id
        +string nome
        +string email
        +string senha
    }

    class Entregador {
        +int id
        +string nome
        +string email
        +string senha
    }

    class Categoria {
        +int id
        +string nome
    }

    class Produto {
        +int id
        +string nome
        +float preco
        +int estoque
        +int categoria_id
        +string imagem
    }

    class Venda {
        +int id
        +int cliente_id
        +string data
        +float total
        +int entregador_id
        +string situacao_entrega
        +int nota_entregador
    }

    class VendaItem {
        +int id
        +int venda_id
        +int produto_id
        +int quantidade
        +float preco_unitario
        +float subtotal
    }

    Categoria "1" --> "0..*" Produto : classifica
    Cliente "1" --> "0..*" Venda : realiza
    Entregador "0..1" --> "0..*" Venda : atende
    Venda "1" *-- "1..*" VendaItem : contém
    Produto "1" --> "0..*" VendaItem : aparece em
```

`VendaItem.subtotal` é calculado como quantidade × preço unitário. `Produto.imagem`, `Venda.entregador_id` e `Venda.nota_entregador` são opcionais. `Venda.situacao_entrega` percorre os estados **Pedido realizado**, **Pedido enviado** e **Pedido entregue**. A avaliação aceita notas inteiras de 1 a 5. No código, `Cliente` e `Entregador` são classes independentes; não há uma classe de usuário comum.

## Estrutura do projeto

```text
projeto/
├── main.py                 # Inicialização da aplicação Streamlit
├── servico.py              # Regras de negócio e validações
├── dao.py                  # Persistência JSON
├── requirements.txt        # Dependências Python
├── interface/              # Telas e componentes da aplicação
├── modelos/                # Entidades e validações dos dados
└── dados/                  # Arquivos JSON e imagens dos produtos
```

## Observações da implementação

- Os arquivos em `dados/` podem conter clientes, pedidos e senhas em texto simples. Use apenas dados de demonstração, não publique esses arquivos com informações pessoais e faça uma cópia antes de editar ou substituir os dados.
- A aplicação registra o pedido e baixa o estoque, mas não integra um serviço de pagamento externo.
- Exclusões respeitam as referências já usadas: uma categoria com produtos, um produto presente em carrinho ou venda, um cliente com vendas e um entregador associado a pedidos não podem ser excluídos.
- O projeto usa `streamlit` como dependência principal; não há banco de dados externo configurado.
