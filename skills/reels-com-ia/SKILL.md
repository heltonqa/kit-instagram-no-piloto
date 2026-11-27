---
name: reels-com-ia
description: Transforma um roteiro em Reels pronto (vertical 1080x1920) sem gravar o rosto e sem gastar nada - narração com voz grátis do edge-tts, imagem ou vídeo por cena (arquivos da pessoa, fotos livres do Wikimedia Commons ou cartela de cor), legenda palavra por palavra com destaque em amarelo e título fixo no topo. Use quando a pessoa pedir "faz o vídeo", "transforma em Reels", "vídeo narrado", "vídeo sem aparecer". Parte do Kit Instagram no Piloto.
---

# Reels com IA

Leia `minha-marca.md` antes (se não existir, rode `comece-aqui`). O roteiro pode vir da skill `roteiro-de-reels` ou `modelar-reels`.

## 1. Conferir as ferramentas (uma vez)

Rode e veja se os três respondem:

```bash
python --version
ffmpeg -version
python -c "import edge_tts"
```

Se faltar algo, explique e ofereça instalar com a permissão da pessoa:
- ffmpeg: Windows `winget install Gyan.FFmpeg` · Mac `brew install ffmpeg`
- edge-tts: `pip install edge-tts`

No Mac, troque `python` por `python3` em todo lugar.

## 2. Montar o roteiro.json

Crie uma pasta para o vídeo (ex.: `reels/2026-01-15-nome/`) e salve o `roteiro.json` nela:

```json
{
  "titulo_fixo": "DICA DO DIA · Unhas em Londres",
  "voz": "pt-BR-AntonioNeural",
  "velocidade": "+8%",
  "destaques": ["unha", "5", "dias"],
  "aviso": "Voz criada com IA",
  "cenas": [
    {"fala": "Sua unha descasca em 5 dias?", "tela": "5 DIAS?", "busca": "manicure nails"},
    {"fala": "O problema quase sempre começa antes da cor.", "imagem": "minhas-fotos/preparo.jpg"},
    {"fala": "Comenta UNHA que eu te mando o passo a passo.", "tela": "COMENTA UNHA"}
  ]
}
```

Campos de cada cena:
- `fala` (obrigatório): o que a voz diz. Uma frase curta.
- `imagem`: foto ou vídeo da pessoa (caminho relativo à pasta do roteiro). **É sempre a melhor opção:** imagem real do negócio vende mais.
- `busca`: se não tiver imagem, busca uma foto livre no Wikimedia Commons (em inglês funciona melhor). O crédito vai para `creditos.txt`.
- `tela`: texto grande no meio da tela (opcional, use em 2 ou 3 cenas no máximo).
- Sem `imagem` nem `busca`, a cena vira uma cartela de cor.

Vozes grátis boas: `pt-BR-AntonioNeural` (masculina), `pt-BR-FranciscaNeural` (feminina), `pt-BR-ThalitaMultilingualNeural` (feminina). Para inglês: `en-US-AndrewNeural`.

## 3. Gerar

```bash
python ~/.claude/skills/reels-com-ia/fazer_reel.py caminho/do/roteiro.json
```

Sai `reel.mp4` e `creditos.txt` na pasta do roteiro. Leva de 1 a 3 minutos.

## 4. Conferir antes de entregar (obrigatório)

1. Tire 6 quadros e olhe: `ffmpeg -i reel.mp4 -vf fps=1/5 confere_%02d.jpg`. Veja se a legenda não cobre nada importante e se as fotos combinam com a fala.
2. Se `whisper` estiver instalado, transcreva e compare com o roteiro: `whisper reel.mp4 --model base --language pt --output_format txt`.
3. Foto do Commons que não combina com a fala: troque a `busca` ou ponha uma `imagem` e gere de novo.

## 5. Na hora de postar (quem posta é a pessoa)

- Ligar o **rótulo de IA** do Instagram (Configurações avançadas, "Adicionar rótulo de IA"), porque a voz é de IA.
- Pôr os créditos das fotos na legenda (ou no comentário fixado).
- Música: se quiser, a pessoa adiciona uma do próprio Instagram, bem baixa, na hora de postar.
- Legenda: skill `legenda-pronta`.
