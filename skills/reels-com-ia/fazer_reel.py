"""Faz um Reels vertical (1080x1920) a partir de um roteiro.json:
narração com voz grátis (edge-tts), imagens ou vídeos por cena (seus arquivos, fotos livres do
Wikimedia Commons ou cartela de cor), legenda palavra por palavra e título fixo no topo.

Uso:  python fazer_reel.py roteiro.json
Saída: reel.mp4 e creditos.txt na mesma pasta do roteiro.
Precisa de: Python 3.9+, ffmpeg no PATH e  pip install edge-tts
"""
import asyncio
import html
import json
import os
import re
import shutil
import subprocess
import sys
import urllib.parse
import urllib.request

W, H, FPS = 1080, 1920, 30
UA = {"User-Agent": "KitInstagramNoPiloto/1.0 (reels-com-ia)"}
CORES = ["0x1B1F3B", "0x2D132C", "0x0F3D3E", "0x3A2E1F", "0x1F2A44"]


def falha(msg):
    print("ERRO:", msg)
    sys.exit(1)


def checar_ferramentas():
    if not shutil.which("ffmpeg") or not shutil.which("ffprobe"):
        falha("ffmpeg não encontrado. Instale: Windows 'winget install Gyan.FFmpeg', Mac 'brew install ffmpeg'.")
    try:
        import edge_tts  # noqa: F401
    except ImportError:
        falha("Falta o edge-tts. Rode: pip install edge-tts")


def duracao(p):
    out = subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p])
    return float(out.strip())


async def narrar(texto, voz, rate, mp3):
    import edge_tts
    try:
        com = edge_tts.Communicate(texto, voz, rate=rate, boundary="WordBoundary")
    except TypeError:  # versões antigas do edge-tts
        com = edge_tts.Communicate(texto, voz, rate=rate)
    palavras = []
    with open(mp3, "wb") as f:
        async for ch in com.stream():
            if ch["type"] == "audio":
                f.write(ch["data"])
            elif ch["type"] == "WordBoundary":
                palavras.append((ch["offset"] / 1e7, (ch["offset"] + ch["duration"]) / 1e7, ch["text"]))
    if not palavras:  # sem tempos: espalha as palavras pela duração
        ws = texto.split()
        d = duracao(mp3)
        palavras = [(d * i / len(ws), d * (i + 1) / len(ws), w) for i, w in enumerate(ws)]
    return palavras


def buscar_commons(busca, destino):
    """Baixa a primeira foto livre do Wikimedia Commons para a busca. Devolve o crédito ou None."""
    q = urllib.parse.urlencode({
        "action": "query", "format": "json", "generator": "search", "gsrnamespace": 6,
        "gsrsearch": f"{busca} filetype:bitmap", "gsrlimit": 8, "prop": "imageinfo",
        "iiprop": "url|extmetadata|size", "iiurlwidth": 1600})
    try:
        req = urllib.request.Request("https://commons.wikimedia.org/w/api.php?" + q, headers=UA)
        dados = json.load(urllib.request.urlopen(req, timeout=30))
    except Exception as e:
        print(f"  aviso: busca no Commons falhou ({e})")
        return None
    paginas = sorted(dados.get("query", {}).get("pages", {}).values(), key=lambda p: p.get("index", 99))
    # primeiro as fotos cujo nome tem as palavras da busca (o Commons às vezes devolve coisa nada a ver)
    termos = [t for t in re.findall(r"\w+", busca.lower()) if len(t) > 2]
    paginas.sort(key=lambda p: -sum(t in p.get("title", "").lower() for t in termos))
    for p in paginas:
        info = (p.get("imageinfo") or [{}])[0]
        url = info.get("thumburl") or info.get("url")
        if not url or info.get("width", 0) < 800:
            continue
        meta = info.get("extmetadata", {})
        autor = re.sub("<[^>]+>", "", html.unescape(meta.get("Artist", {}).get("value", "autor desconhecido"))).strip()
        lic = meta.get("LicenseShortName", {}).get("value", "licença livre")
        try:
            req = urllib.request.Request(url, headers=UA)
            with open(destino, "wb") as f:
                f.write(urllib.request.urlopen(req, timeout=60).read())
            return f"{p.get('title', '')} · {autor} · {lic} · Wikimedia Commons"
        except Exception:
            continue
    return None


def ass_t(t):
    return f"{int(t // 3600)}:{int(t % 3600 // 60):02d}:{t % 60:05.2f}"


def limpar_ass(t):
    return t.replace("{", "(").replace("}", ")").replace("\n", "\\N")


def clipe(cena_visual, d, k, tmp, cor):
    """Gera o clipe mudo da cena com d segundos."""
    out = os.path.join(tmp, f"c{k:02d}.mp4")
    n = int(d * FPS) + 2
    cover = f"scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H}"
    base = ["ffmpeg", "-y", "-v", "error"]
    enc = ["-t", f"{d:.3f}", "-r", str(FPS), "-an", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20",
           "-pix_fmt", "yuv420p", out]
    if cena_visual and cena_visual.lower().endswith((".mp4", ".mov", ".webm", ".mkv")):
        cmd = base + ["-stream_loop", "-1", "-i", cena_visual, "-vf", cover + ",setsar=1"] + enc
    elif cena_visual:
        z = f"1+0.12*on/{n}" if k % 2 == 0 else f"1.12-0.12*on/{n}"
        vf = (f"scale={W*2}:{H*2}:force_original_aspect_ratio=increase,crop={W*2}:{H*2},"
              f"zoompan=z='{z}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={n}:s={W}x{H}:fps={FPS},setsar=1")
        cmd = base + ["-loop", "1", "-i", cena_visual, "-vf", vf] + enc
    else:
        cmd = base + ["-f", "lavfi", "-i", f"color=c={cor}:s={W}x{H}:r={FPS}", "-vf", "vignette=PI/4"] + enc
    subprocess.run(cmd, check=True)
    return out


async def main():
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(1)
    checar_ferramentas()
    caminho = os.path.abspath(sys.argv[1])
    pasta = os.path.dirname(caminho)
    with open(caminho, encoding="utf-8") as f:
        r = json.load(f)
    tmp = os.path.join(pasta, "_tmp_reel")
    os.makedirs(tmp, exist_ok=True)
    voz = r.get("voz", "pt-BR-AntonioNeural")
    rate = r.get("velocidade", "+8%")
    destaques = {w.lower() for w in r.get("destaques", [])}
    cenas = r["cenas"]
    creditos, partes, legendas, telas, t0 = [], [], [], [], 0.0

    for i, c in enumerate(cenas):
        print(f"Cena {i+1}/{len(cenas)}: {c['fala'][:50]}")
        mp3 = os.path.join(tmp, f"v{i:02d}.mp3")
        pal = await narrar(c["fala"], voz, rate, mp3)
        d = duracao(mp3) + float(c.get("pausa", 0.15))
        visual = None
        if c.get("imagem"):
            visual = c["imagem"] if os.path.isabs(c["imagem"]) else os.path.join(pasta, c["imagem"])
            if not os.path.exists(visual):
                print(f"  aviso: não achei {visual}, uso cartela")
                visual = None
        elif c.get("busca"):
            dest = os.path.join(tmp, f"foto{i:02d}.jpg")
            cred = buscar_commons(c["busca"], dest)
            if cred:
                visual = dest
                creditos.append(f"Cena {i+1}: {cred}")
            else:
                print("  aviso: nenhuma foto livre achada, uso cartela")
        partes.append((mp3, d, visual))
        grupo = []
        for a, b, w in pal:  # legenda em grupos de até 3 palavras, sem passar de uma cena para outra
            grupo.append((t0 + a, t0 + b, w))
            if len(grupo) == 3 or re.search(r"[.!?,:]$", w):
                legendas.append(grupo)
                grupo = []
        if grupo:
            legendas.append(grupo)
        if c.get("tela"):
            telas.append((t0, t0 + d, c["tela"]))
        t0 += d
    total = t0

    # áudio
    lista = os.path.join(tmp, "voz.txt")
    with open(lista, "w", encoding="utf-8") as f:
        for k, (mp3, d, _) in enumerate(partes):
            wav = os.path.join(tmp, f"v{k:02d}.wav")
            subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", mp3, "-af", f"apad=whole_dur={d}", "-ar", "48000",
                            "-ac", "2", wav], check=True)
            f.write(f"file '{wav.replace(os.sep, '/')}'\n")
    voz_wav = os.path.join(tmp, "voz.wav")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", lista, "-c", "copy", voz_wav],
                   check=True)

    # vídeo
    clipes = [clipe(v, d, k, tmp, CORES[k % len(CORES)]) for k, (_, d, v) in enumerate(partes)]
    with open(os.path.join(tmp, "clipes.txt"), "w", encoding="utf-8") as f:
        for c in clipes:
            f.write(f"file '{c.replace(os.sep, '/')}'\n")
    mudo = os.path.join(tmp, "mudo.mp4")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i",
                    os.path.join(tmp, "clipes.txt"), "-c", "copy", mudo], check=True)

    # textos na tela (ASS)
    amarelo = "&H0000D7FF&"
    with open(os.path.join(tmp, "leg.ass"), "w", encoding="utf-8") as f:
        f.write("[Script Info]\nScriptType: v4.00+\nPlayResX: 1080\nPlayResY: 1920\n\n[V4+ Styles]\n"
                "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, "
                "Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, "
                "Alignment, MarginL, MarginR, MarginV, Encoding\n"
                "Style: Leg,Arial Black,78,&H00FFFFFF,&H00FFFFFF,&H00000000,&H80000000,1,0,0,0,100,100,0,0,1,6,2,2,70,70,430,1\n"
                "Style: Tela,Arial Black,96,&H00FFFFFF,&H00FFFFFF,&H00000000,&HA0000000,1,0,0,0,100,100,0,0,3,24,0,5,80,80,0,1\n"
                "Style: Topo,Arial Black,40,&H00FFFFFF,&H00FFFFFF,&H00000000,&H96000000,1,0,0,0,100,100,1,0,3,14,0,8,60,60,110,1\n"
                "Style: Aviso,Arial,30,&H00FFFFFF,&H00FFFFFF,&H00000000,&H00000000,0,0,0,0,100,100,0,0,1,2,0,2,40,40,60,1\n\n"
                "[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n")
        for g in legendas:
            a, b = g[0][0], max(g[-1][1], g[0][0] + 0.4)
            txt = " ".join((f"{{\\c{amarelo}}}{limpar_ass(w.upper())}{{\\c&H00FFFFFF&}}"
                            if re.sub(r"\W", "", w.lower()) in destaques else limpar_ass(w.upper())) for _, _, w in g)
            f.write(f"Dialogue: 2,{ass_t(a)},{ass_t(b)},Leg,,0,0,0,,{{\\fscx108\\fscy108\\t(0,90,\\fscx100\\fscy100)}}{txt}\n")
        for a, b, t in telas:
            f.write(f"Dialogue: 1,{ass_t(a)},{ass_t(b)},Tela,,0,0,0,,{{\\fad(100,100)}}{limpar_ass(t)}\n")
        if r.get("titulo_fixo"):
            f.write(f"Dialogue: 0,{ass_t(0)},{ass_t(total)},Topo,,0,0,0,,{limpar_ass(r['titulo_fixo'])}\n")
        if r.get("aviso"):
            f.write(f"Dialogue: 0,{ass_t(0)},{ass_t(total)},Aviso,,0,0,0,,{limpar_ass(r['aviso'])}\n")

    final = os.path.join(pasta, r.get("saida", "reel.mp4"))
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", "mudo.mp4", "-i", "voz.wav", "-vf", "ass=leg.ass",
                    "-c:v", "libx264", "-preset", "medium", "-crf", "21", "-c:a", "aac", "-b:a", "160k",
                    "-shortest", "-movflags", "+faststart", final], check=True, cwd=tmp)
    with open(os.path.join(pasta, "creditos.txt"), "w", encoding="utf-8") as f:
        f.write("Voz: edge-tts (" + voz + "), voz criada com IA.\n")
        f.write("\n".join(creditos) + ("\n" if creditos else ""))
    print(f"\nPronto: {final} ({total:.1f} s)")
    print("Créditos em creditos.txt. Assista inteiro antes de postar.")


if __name__ == "__main__":
    asyncio.run(main())
