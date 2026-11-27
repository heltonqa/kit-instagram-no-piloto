---
name: o-que-viraliza
description: Descobre quais Reels estão viralizando no nicho da pessoa comparando cada vídeo com a média da própria conta que postou, e mostra o formato de gancho que se repete nos melhores. Use quando a pessoa pedir "o que está viralizando", "referências do meu nicho", "analisa esse perfil", "por que esse vídeo bombou". Gera o arquivo virais.md. Parte do Kit Instagram no Piloto.
---

# O que viraliza

Leia `minha-marca.md` antes (se não existir, rode `comece-aqui`).

## A ideia principal

Número grande de views não prova nada sozinho. Uma conta enorme faz 500 mil views num dia comum. Uma conta pequena que faz 500 mil achou algo que dá para copiar o **formato**.

Por isso, cada Reels é comparado com a **mediana** da própria conta (o valor do meio entre os últimos 12 Reels). Esse número é o **múltiplo**:

- acima de 3x: sinal forte, vale estudar
- entre 1,5x e 3x: bom
- abaixo de 1,5x: dia normal da conta, não ensina nada

## Passo 1: escolher 5 a 10 contas

Peça para a pessoa ou sugira e peça o OK: contas do mesmo nicho um pouco maiores que ela, e 2 ou 3 de outro nicho com o mesmo público.

## Passo 2: anotar (no ritmo de uma pessoa)

Se o Claude tiver navegador e a pessoa estiver logada, abra a aba Reels de cada conta e **só leia**. Nunca curta, siga ou comente. Nunca peça a senha. Não faça coleta em massa: 10 contas, uns 12 Reels cada, já bastam. Se não tiver navegador, peça para a pessoa colar as informações.

Anote numa planilha de texto separada por TAB chamada `anotados.tsv`:

```
conta	views	gancho	segundos
@conta1	412 mil	Ninguém fala isso sobre aluguel em Londres	28
@conta1	9,8 mil	Meu dia como faxineira	45
```

Pode escrever "412 mil", "1,2 mi" ou "15.300". Anote todos os Reels que olhou de cada conta, inclusive os fracos, porque a mediana sai deles.

## Passo 3: rodar o ranking

```bash
python ranking.py anotados.tsv
```

O arquivo fica em `~/.claude/skills/o-que-viraliza/ranking.py` (no Mac use `python3`). Ele calcula a mediana de cada conta, o múltiplo de cada Reels, ordena do maior para o menor e grava `virais.md`.

## Passo 4: explicar sem exagerar

Diga só o que os dados mostram:

1. Os 5 maiores múltiplos e o gancho de cada um.
2. O que os Reels de cima têm em comum (tipo de gancho, tamanho, assunto), contando quantos de quantos. Ex.: "4 dos 6 primeiros começam com uma pergunta".
3. O tamanho da amostra: com menos de 30 Reels, avise que é só uma pista.

## Passo 5: transformar em ideia

Para os 3 formatos de cima, escreva um gancho novo para a marca da pessoa. **Copie o formato, nunca o vídeo:** nada de repetir mais de 4 palavras seguidas do gancho original. Ofereça passar para a skill `roteiro-de-reels`.
