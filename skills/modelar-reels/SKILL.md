---
name: modelar-reels
description: Estuda um vídeo que viralizou (link ou arquivo) e entrega um roteiro novo para a marca da pessoa com a mesma estrutura (gancho, ritmo, cenas, texto na tela, chamada), sem copiar falas nem imagens. Use quando a pessoa disser "modela esse vídeo", "faz um igual a esse", "quero nesse estilo", "copia a estrutura" ou mandar o link de um vídeo de outra pessoa. Parte do Kit Instagram no Piloto.
---

# Modelar vídeo

Leia `minha-marca.md` antes (se não existir, rode `comece-aqui`).

**Modelar é copiar a estrutura, não o conteúdo.** Fala, imagem, música e voz de outra pessoa nunca entram no vídeo novo.

## 1. Pegar o vídeo

- **Arquivo:** use direto.
- **Link:** se `yt-dlp` estiver instalado, baixe só para estudar: `yt-dlp -o original.mp4 "LINK"`. Se não estiver, peça para a pessoa salvar o vídeo e mandar o arquivo, ou contar o que acontece nele.
- Guarde o original numa pasta `referencia/`. Ele não é publicado em lugar nenhum.

## 2. Estudar

Se `whisper` estiver instalado, transcreva: `whisper original.mp4 --model base --output_format txt`.
Se `ffmpeg` estiver instalado, tire um quadro a cada 2 segundos para ver as cenas: `ffmpeg -i original.mp4 -vf fps=0.5 quadro_%02d.jpg`.

Anote:

```
FICHA DO ORIGINAL
Duração: ... s · Cenas: ... (uma troca a cada ... s)
Gancho (primeira frase e texto na tela): ...
Tipo de gancho: contrário / número / problema / curiosidade / lista / antes e depois / pergunta
Estrutura: 1) gancho 2) ... 3) ... 4) chamada
Texto na tela: fixo no topo? legenda palavra por palavra? cores?
Som: voz, música, efeitos
Chamada final: ...
Por que funcionou (hipótese): ...
```

## 3. Escrever o novo

Mesmo tipo de gancho, mesma ordem de partes, duração parecida, mesmo ritmo de cortes. O assunto, as falas e os exemplos são da marca da pessoa. Regra prática: nunca repetir mais de 4 palavras seguidas do original.

Entregue no formato da skill `roteiro-de-reels` (tabela de cenas). Se a pessoa quiser o vídeo pronto, gere o `roteiro.json` e chame `reels-com-ia`.

## 4. Conferir

Mostre lado a lado: estrutura do original e do novo. Confirme que nenhum número, depoimento ou história foi inventado.
