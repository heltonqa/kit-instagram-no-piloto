"""Limpa marcas de texto de IA em português.
Uso: python limpar.py texto.txt   (grava texto_limpo.txt e lista o que precisa reescrever)"""
import os
import re
import sys

INVISIVEIS = ["​", "‌", "‍", "⁠", "﻿", "­"]

FRASES_FEITAS = [
    "no mundo de hoje", "nos dias de hoje", "no cenário atual", "em um mundo cada vez mais",
    "vale ressaltar", "vale destacar", "é importante destacar", "é importante lembrar",
    "não é só", "não é apenas", "mais do que nunca", "sem sombra de dúvidas", "sem dúvida alguma",
    "descubra como", "descubra o segredo", "o segredo que ninguém", "você não vai acreditar",
    "transforme sua vida", "leve seu negócio ao próximo nível", "próximo nível", "jornada",
    "potencializar", "alavancar", "desbloquear", "mergulhar fundo", "mergulhe", "embarque",
    "em suma", "em resumo", "por fim, mas não menos importante", "além disso,", "ademais",
    "fique ligado", "bora nessa", "ferramenta poderosa", "verdadeiro divisor de águas",
    "divisor de águas", "game changer", "revolucionar", "revolucionário", "incrível jornada",
    "no fim do dia", "é aqui que entra", "e o melhor:", "spoiler:", "resultado garantido",
]


def limpar(texto):
    for c in INVISIVEIS:
        texto = texto.replace(c, "")
    texto = re.sub(r"\s*[—–]\s*", ", ", texto)  # travessão vira vírgula
    texto = re.sub(r",\s*,", ",", texto)
    texto = re.sub(r"[ \t]+", " ", texto)
    texto = texto.replace(" ,", ",")
    return texto


def apontar(texto):
    achados = []
    for n, linha in enumerate(texto.splitlines(), 1):
        baixo = linha.lower()
        for f in FRASES_FEITAS:
            if f in baixo:
                achados.append((n, f, linha.strip()))
        if len(re.findall(r"\w+", linha)) > 35:
            achados.append((n, "frase longa demais", linha.strip()[:80]))
    return achados


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(1)
    origem = sys.argv[1]
    with open(origem, encoding="utf-8") as f:
        original = f.read()
    tracos = len(re.findall(r"[—–]", original))
    limpo = limpar(original)
    base, ext = os.path.splitext(origem)
    destino = f"{base}_limpo{ext or '.txt'}"
    with open(destino, "w", encoding="utf-8") as f:
        f.write(limpo)
    print(f"Travessões trocados: {tracos}")
    achados = apontar(limpo)
    if achados:
        print("\nREESCREVER:")
        for n, f_, linha in achados:
            print(f" linha {n}: \"{f_}\" -> {linha}")
    else:
        print("Nenhuma frase feita encontrada.")
    print(f"\nGravado em {destino}")


if __name__ == "__main__":
    main()
