#!/bin/bash
# Copia as skills do Kit Instagram no Piloto para ~/.claude/skills
DESTINO="$HOME/.claude/skills"
mkdir -p "$DESTINO"
cd "$(dirname "$0")/skills" || exit 1
for s in */; do
  rm -rf "$DESTINO/${s%/}"
  cp -R "$s" "$DESTINO/"
  echo "instalada: ${s%/}"
done
echo ""
echo "Pronto. Feche e abra o Claude Code e escreva: comece aqui"
command -v ffmpeg >/dev/null || echo "Para fazer videos instale o ffmpeg: brew install ffmpeg"
python3 -c "import edge_tts" 2>/dev/null || echo "Para as vozes: pip3 install edge-tts"
