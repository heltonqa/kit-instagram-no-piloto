"""Confere uma legenda de Instagram. Uso: python conferir_legenda.py legenda.txt"""
import re
import sys

PROIBIDO = ["link na bio", "—", "–", "no mundo de hoje", "você não vai acreditar", "segredo que ninguém",
            "resultado garantido", "fique rico"]


def conferir(texto):
    avisos = []
    linhas = [l for l in texto.strip().splitlines()]
    primeira = linhas[0] if linhas else ""
    if len(primeira) > 120:
        avisos.append(f"Primeira linha com {len(primeira)} caracteres: o Instagram corta antes. Deixe até 120.")
    if re.match(r"(?i)^(oi|olá|ola|bom dia|boa tarde|boa noite)\b", primeira.strip()):
        avisos.append("A primeira linha começa com cumprimento. Comece pelo assunto.")
    tags = re.findall(r"#\w+", texto)
    if len(tags) > 5:
        avisos.append(f"{len(tags)} hashtags. Use no máximo 5.")
    for p in PROIBIDO:
        if p.lower() in texto.lower():
            avisos.append(f"Tem \"{p}\". Troque.")
    if not re.search(r"(?i)comenta|comente|salva|salve|manda pra|envia pra|chama no direct", texto):
        avisos.append("Não achei uma chamada (comentar, salvar, mandar para alguém).")
    if len(texto) > 2200:
        avisos.append(f"{len(texto)} caracteres. O limite do Instagram é 2.200.")
    print(f"Primeira linha ({len(primeira)} car.): {primeira}")
    print(f"Hashtags: {len(tags)} · Tamanho: {len(texto)} caracteres")
    if avisos:
        print("\nARRUMAR:")
        for a in avisos:
            print(" -", a)
    else:
        print("\nTudo certo.")
    return avisos


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(1)
    with open(sys.argv[1], encoding="utf-8") as f:
        conferir(f.read())
