from math import isfinite


class Modelo:
    campos = ()

    @staticmethod
    def validar_texto(valor, descricao, aparar=True):
        if not isinstance(valor, str) or not valor.strip():
            raise ValueError(f"{descricao} não pode ficar vazio.")

        if aparar:
            return valor.strip()
        return valor

    @staticmethod
    def validar_valor_nao_negativo(valor, descricao):
        try:
            valor_numerico = float(valor)
        except (TypeError, ValueError):
            raise ValueError(f"{descricao} deve ser numérico.") from None

        if not isfinite(valor_numerico) or valor_numerico < 0:
            raise ValueError(f"{descricao} não pode ser negativo.")

        return valor_numerico

    def para_dicionario(self):
        dados = {}
        for campo in self.campos:
            dados[campo] = getattr(self, campo)
        return dados

    @classmethod
    def de_dicionario(cls, dados):
        campos_conhecidos = {
            campo: valor
            for campo, valor in dados.items()
            if campo in cls.campos
        }
        return cls(**campos_conhecidos)

    to_dict = para_dicionario
    from_dict = de_dicionario
