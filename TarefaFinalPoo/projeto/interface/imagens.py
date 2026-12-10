from pathlib import Path
from uuid import uuid4


PASTA_PROJETO = Path(__file__).resolve().parent.parent
PASTA_IMAGENS = PASTA_PROJETO / "dados" / "imagens"
EXTENSOES_PERMITIDAS = (".png", ".jpg", ".jpeg")


def salvar_imagem_produto(arquivo_enviado):
    if arquivo_enviado is None:
        return None

    extensao = Path(arquivo_enviado.name).suffix.lower()
    if extensao not in EXTENSOES_PERMITIDAS:
        raise ValueError("A imagem deve estar no formato PNG ou JPG.")

    PASTA_IMAGENS.mkdir(parents=True, exist_ok=True)
    nome_arquivo = f"{uuid4().hex}{extensao}"
    caminho_arquivo = PASTA_IMAGENS / nome_arquivo
    caminho_arquivo.write_bytes(arquivo_enviado.getvalue())

    caminho_relativo = caminho_arquivo.relative_to(PASTA_PROJETO)
    return caminho_relativo.as_posix()


def obter_caminho_imagem(imagem):
    if not imagem:
        return None

    caminho_imagem = (PASTA_PROJETO / imagem).resolve()
    pasta_imagens = PASTA_IMAGENS.resolve()

    try:
        caminho_imagem.relative_to(pasta_imagens)
    except ValueError:
        return None

    if not caminho_imagem.is_file():
        return None

    return caminho_imagem
