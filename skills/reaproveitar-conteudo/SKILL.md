---
name: reaproveitar-conteudo
description: Transforma um conteúdo longo (vídeo do YouTube, live, podcast, aula, áudio, texto) numa semana de posts para o Instagram - cortes de Reels com o tempo exato de cada trecho, roteiros novos e ideias de carrossel - cada um com o seu gancho. Use quando a pessoa disser "reaproveita esse vídeo", "transforma em Reels", "tenho uma live gravada", "corta isso em vários". Parte do Kit Instagram no Piloto.
---

# Reaproveitar conteúdo

Leia `minha-marca.md` antes (se não existir, rode `comece-aqui`).

## 1. Pegar o texto

- **Vídeo ou áudio da pessoa:** se `whisper` estiver instalado, transcreva com os tempos: `whisper arquivo.mp4 --model base --output_format srt`. Senão, peça a transcrição (o YouTube gera em "Mostrar transcrição").
- **Texto:** use direto.

## 2. Achar os trechos que se sustentam sozinhos

Um bom trecho:
- faz sentido sem o resto do vídeo;
- tem uma ideia só (uma dica, uma história, uma opinião forte, um número);
- dura de 15 a 60 segundos.

Procure frases fortes, histórias com começo e fim, respostas a perguntas, discordâncias e números reais.

## 3. Entrega

```
DE: [nome do conteúdo] · X trechos encontrados

CORTES (vídeo da própria pessoa)
1. 03:12 a 03:48 · Gancho na tela: "..." · Por que funciona: ...
2. ...

ROTEIROS NOVOS (ideia que precisa ser regravada ou virar reels-com-ia)
1. Gancho: "..." · Base: trecho 07:30

CARROSSEL
1. Capa: "..." · telas: ...
```

Para cortar de verdade, se `ffmpeg` estiver instalado:
`ffmpeg -ss 00:03:12 -to 00:03:48 -i video.mp4 -vf "crop=ih*9/16:ih" corte1.mp4`
(isso recorta para vertical pelo centro; confira se a pessoa ficou dentro do quadro).

Só use trechos de conteúdo da própria pessoa ou que ela tenha direito de usar.
