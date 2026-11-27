---
name: tirar-cara-de-ia
description: Tira a cara de texto de IA de legendas, roteiros, comentários e mensagens - remove travessões, frases feitas e clichês de IA em português com o limpar.py e reescreve no jeito de falar da pessoa. Use quando a pessoa disser "isso tá com cara de ChatGPT", "humaniza", "tira os travessões", e antes de entregar qualquer texto para postar. Parte do Kit Instagram no Piloto.
---

# Tirar cara de IA

Leia `minha-marca.md` antes (o jeito de falar da pessoa está lá).

## 1. Rodar o limpador

Salve o texto em `texto.txt` e rode:

```bash
python ~/.claude/skills/tirar-cara-de-ia/limpar.py texto.txt
```

Ele troca travessões, apaga caracteres invisíveis e lista as frases feitas que encontrou, com a linha de cada uma. Grava o resultado em `texto_limpo.txt`.

## 2. Reescrever o que ele apontou

O script só aponta. Quem reescreve é você, seguindo:

- Frase curta. Uma ideia por frase.
- Palavras que a pessoa usa (veja as legendas dela no `minha-marca.md`).
- Exemplo concreto no lugar de adjetivo ("atendo das 7h às 22h" em vez de "atendimento flexível").
- Nada de três adjetivos seguidos, de "não é só X, é Y", de pergunta retórica no começo de todo parágrafo.
- Emoji só se a pessoa usa.

## 3. Entregar

O texto final e, embaixo, em uma linha, o que mudou ("tirei 3 travessões e 2 frases feitas").
