---
name: legenda-pronta
description: Escreve a legenda do post ou Reels do Instagram com a primeira linha que aparece antes do "mais", o corpo curto, a chamada com a palavra do comentário e até 5 hashtags, e confere tudo com o conferir_legenda.py. Use quando a pessoa pedir "legenda", "descrição do post", "hashtags", "o que escrevo no post". Parte do Kit Instagram no Piloto.
---

# Legenda pronta

Leia `minha-marca.md` antes (se não existir, rode `comece-aqui`).

## Como montar

1. **Primeira linha (até 120 caracteres):** é o que aparece antes do "... mais". Repete ou completa o gancho do vídeo. Nada de "Olá pessoal".
2. **Corpo:** 2 a 5 frases curtas. Uma ideia útil ou o contexto do vídeo. Linhas separadas, fáceis de ler no celular.
3. **Chamada:** uma só, com a palavra do `minha-marca.md`. Ex.: `Comenta QUERO que eu te mando no direct.` Nunca "link na bio".
4. **Palavras de busca:** use no texto as palavras que o cliente digitaria na busca do Instagram (ex.: "unhas em Londres"). Hoje a busca lê a legenda.
5. **Hashtags:** no máximo 5, específicas do assunto e do lugar. Nada de #love #instagood.
6. **IA:** se o vídeo tem voz ou imagem de IA, inclua uma linha: `Voz criada com IA.` ou `Imagens geradas com IA.`

## Conferir antes de entregar

Salve a legenda num arquivo `legenda.txt` e rode:

```bash
python conferir_legenda.py legenda.txt
```

(o arquivo fica na pasta desta skill: `~/.claude/skills/legenda-pronta/conferir_legenda.py`; no Mac use `python3`). Arrume o que ele apontar.

## Entrega

A legenda pronta para copiar, uma versão alternativa da primeira linha e o resultado da conferência.
