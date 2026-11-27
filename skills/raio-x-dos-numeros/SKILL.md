---
name: raio-x-dos-numeros
description: Lê os números dos posts da própria pessoa (views, curtidas, salvamentos, envios, seguidores ganhos) e mostra o que está funcionando - compara cada post com a mediana da conta, separa os 5 melhores e os 5 piores e diz o que fazer mais e o que parar. Use quando a pessoa mandar prints das estatísticas ou perguntar "o que está funcionando", "por que esse flopou", "analisa meus números". Parte do Kit Instagram no Piloto.
---

# Raio-x dos números

Leia `minha-marca.md` antes (se não existir, rode `comece-aqui`).

## 1. Pegar os dados

Peça os últimos 15 a 30 posts. O jeito mais fácil: no app, **Painel profissional → Insights da conta → Conteúdo compartilhado**, e prints de cada post com: visualizações, curtidas, comentários, compartilhamentos, salvamentos e seguidores ganhos. Se a pessoa tiver Meta Business Suite no computador, dá para exportar em planilha.

Monte uma tabela separada por TAB (`meus-posts.tsv`) com as colunas `conta`, `views`, `gancho` (e o que mais tiver). Use o @ da pessoa na coluna conta e rode o ranking da skill `o-que-viraliza`:

```bash
python ~/.claude/skills/o-que-viraliza/ranking.py meus-posts.tsv --saida meus-numeros.md
```

## 2. O que olhar

| Número | O que diz |
|---|---|
| Views ÷ mediana da conta | se o post foi além do normal |
| Envios ÷ views | se a pessoa achou bom o bastante para mandar a alguém (o sinal mais forte para alcance) |
| Salvamentos ÷ views | se foi útil |
| Seguidores ganhos ÷ views | se o post convence a seguir |
| Retenção (no Reels, "visualização média") | se o gancho segurou |

## 3. Entrega

```
SEUS NÚMEROS · X posts · mediana Y views

5 MELHORES (múltiplo) e o que têm em comum
5 PIORES e o que têm em comum

FAÇA MAIS: ...
PARE: ...
TESTE NA PRÓXIMA SEMANA: ... (um teste só, para saber o que mudou)
```

Diga o tamanho da amostra. Com menos de 15 posts, é pista, não conclusão. Nunca invente número que não está no print.
