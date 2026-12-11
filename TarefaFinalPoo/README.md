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
