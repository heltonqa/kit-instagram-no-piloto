# Copia as skills do Kit Instagram no Piloto para a pasta .claude\skills do usuario
$destino = Join-Path $env:USERPROFILE ".claude\skills"
New-Item -ItemType Directory -Force $destino | Out-Null
$origem = Join-Path $PSScriptRoot "skills"
Get-ChildItem $origem -Directory | ForEach-Object {
  $alvo = Join-Path $destino $_.Name
  if (Test-Path $alvo) { Remove-Item -Recurse -Force $alvo }
  Copy-Item -Recurse $_.FullName $alvo
  Write-Host "instalada: $($_.Name)"
}
Write-Host ""
Write-Host "Pronto. Feche e abra o Claude Code e escreva: comece aqui"
if (-not (Get-Command ffmpeg -ErrorAction SilentlyContinue)) { Write-Host "Para fazer videos instale o ffmpeg: winget install Gyan.FFmpeg" }
python -c "import edge_tts" 2>$null; if ($LASTEXITCODE -ne 0) { Write-Host "Para as vozes: pip install edge-tts" }
Read-Host "Aperte Enter para fechar"
