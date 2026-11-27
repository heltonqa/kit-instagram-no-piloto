"""Ranking de Reels pelo múltiplo sobre a mediana da conta.
Uso: python ranking.py anotados.tsv [--saida virais.md]
O arquivo precisa das colunas: conta, views, gancho (segundos é opcional), separadas por TAB."""
import csv
import re
import statistics
import sys
from collections import defaultdict


def numero(txt):
    t = str(txt).strip().lower().replace(" ", "")
    mult = 1
    if t.endswith(("mi", "m")) and not t.endswith("mil"):
        mult, t = 1_000_000, re.sub(r"(mi|m)$", "", t)
    elif t.endswith(("mil", "k")):
        mult, t = 1_000, re.sub(r"(mil|k)$", "", t)
    if mult > 1:
        t = t.replace(".", "").replace(",", ".") if "," in t else t
    else:
        t = t.replace(".", "").replace(",", "")
    try:
        return float(t) * mult
    except ValueError:
        return None


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(1)
    entrada = sys.argv[1]
    saida = sys.argv[sys.argv.index("--saida") + 1] if "--saida" in sys.argv else "virais.md"
    with open(entrada, encoding="utf-8") as f:
        linhas = list(csv.DictReader(f, delimiter="\t"))
    por_conta = defaultdict(list)
    for l in linhas:
        v = numero(l.get("views", ""))
        if v is not None:
            l["_v"] = v
            por_conta[l["conta"].strip()].append(l)
    resultado = []
    for conta, reels in por_conta.items():
        med = statistics.median([r["_v"] for r in reels])
        for r in reels:
            r["_med"], r["_x"] = med, (r["_v"] / med if med else 0)
            resultado.append(r)
    resultado.sort(key=lambda r: r["_x"], reverse=True)

    def fmt(n):
        return f"{n/1_000_000:.1f} mi" if n >= 1_000_000 else (f"{n/1000:.1f} mil" if n >= 1000 else f"{n:.0f}")

    out = [f"# O que viraliza\n", f"{len(resultado)} Reels de {len(por_conta)} contas. Base: mediana de cada conta.\n",
           "| Múltiplo | Conta | Views | Mediana da conta | Seg. | Gancho |", "|---|---|---|---|---|---|"]
    for r in resultado:
        out.append(f"| {r['_x']:.1f}x | {r['conta']} | {fmt(r['_v'])} | {fmt(r['_med'])} | {r.get('segundos','') or ''} | {r.get('gancho','')} |")
    fortes = [r for r in resultado if r["_x"] >= 3]
    out.append(f"\nAcima de 3x (sinal forte): {len(fortes)}")
    if len(resultado) < 30:
        out.append("Amostra pequena (menos de 30 Reels): trate como pista, não como regra.")
    pequenas = [c for c, rs in por_conta.items() if len(rs) < 5]
    if pequenas:
        out.append("Contas com menos de 5 Reels anotados (mediana fraca): " + ", ".join(pequenas))
    texto = "\n".join(out) + "\n"
    with open(saida, "w", encoding="utf-8") as f:
        f.write(texto)
    print(texto)
    print(f"Gravado em {saida}")


if __name__ == "__main__":
    main()
