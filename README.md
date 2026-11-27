# Kit Instagram no Piloto

**Baixar o kit:** [kit-instagram-no-piloto (.zip)](https://github.com/heltonqa/kit-instagram-no-piloto/archive/refs/heads/main.zip)


16 skills grátis para o Claude Code cuidar do seu Instagram com você: nota do perfil, o que viraliza no seu nicho, roteiro, vídeo narrado pronto, carrossel, legenda, stories, comentários, direct, semana de posts, métricas e mais.

Feito por @helton.evolucao. Grátis. Nada é postado sem você aprovar.

## O que vem no kit

| Skill | O que faz |
|---|---|
| comece-aqui | porta de entrada: monta a ficha da sua marca e escolhe a skill certa |
| raio-x-do-perfil | nota do perfil e bio reescrita |
| o-que-viraliza | acha os Reels que bombaram no seu nicho (comparando com a média de cada conta) |
| roteiro-de-reels | 3 ganchos com nota e roteiro por cenas |
| reels-com-ia | transforma o roteiro em vídeo pronto, narrado e legendado, sem gravar e sem gastar |
| carrossel-pronto | texto de cada tela e prompts para gerar as imagens no ChatGPT |
| legenda-pronta | legenda conferida, com chamada e até 5 hashtags |
| semana-pronta | o que postar em cada dia da semana |
| modelar-reels | estuda um vídeo que viralizou e cria um roteiro novo com a mesma estrutura |
| stories-do-dia | sequência de stories com a figurinha certa em cada tela |
| responder-comentarios | respostas para os comentários dos seus posts, na ordem do que importa |
| comentar-com-estrategia | comentários para deixar em perfis maiores do seu público |
| direct-que-responde | mensagens de direct e o texto pronto para a resposta automática no ManyChat |
| reaproveitar-conteudo | transforma live, vídeo longo ou podcast em uma semana de posts |
| raio-x-dos-numeros | lê as suas estatísticas e diz o que fazer mais e o que parar |
| tirar-cara-de-ia | tira travessões e frases feitas de IA dos seus textos |

## Como instalar (5 minutos)

Você precisa do **Claude Code** instalado (app do Claude, aba Code, ou no terminal).

**Jeito mais fácil:** abra o Claude Code na pasta onde você baixou o kit e escreva:

> Instala as skills da pasta skills deste kit na minha pasta de skills do Claude Code e confere se o Python, o ffmpeg e o edge-tts estão instalados.

**Ou faça na mão:**

- **Windows:** clique com o botão direito em `instalar-windows.ps1` e escolha "Executar com o PowerShell".
- **Mac:** abra o Terminal na pasta do kit e rode `bash instalar-mac.sh`.

Os dois copiam as skills para a pasta `.claude/skills` do seu usuário. Feche e abra o Claude Code depois.

### Para fazer vídeos (skill reels-com-ia)

Precisa de 3 coisas grátis:

1. **Python** (python.org)
2. **ffmpeg**: Windows `winget install Gyan.FFmpeg` · Mac `brew install ffmpeg`
3. **edge-tts** (as vozes): `pip install edge-tts`

As outras skills funcionam sem nada disso.

## Como usar

Abra o Claude Code numa pasta só para o seu Instagram e escreva:

> comece aqui

Ele faz 8 perguntas sobre a sua marca e salva o arquivo `minha-marca.md`. Depois é só pedir do seu jeito:

- "dá uma nota pro meu perfil" (mande o print)
- "faz um roteiro de Reels sobre ..."
- "transforma esse roteiro em vídeo"
- "monta minha semana"
- "faz um carrossel sobre ..."
- "modela esse vídeo: [link]"

## Combinados

- Nada é postado sozinho. O kit prepara, você revisa e posta.
- Nunca coloque sua senha no Claude.
- Confira tudo antes de postar. IA erra.
- Vídeo com voz de IA: ligue o rótulo de IA do Instagram.
