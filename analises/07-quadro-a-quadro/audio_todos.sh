#!/bin/bash
# Áudio em faixas de todas as referências, lendo do Drive (G:). As faixas ficam numa pasta temporária de cada execução.
# Correção de 26/12/2026 (revisão A01 e A02; versão anterior em docs/metodo-anterior-2026-12-26/): não pula vídeo só
# porque existe um resumo velho, diz FALHOU quando dá erro e separa "sem áudio" (código 2) de falha.
set -uo pipefail
shopt -s nullglob
export PATH="$PATH:/c/Users/Pichau/AppData/Local/Microsoft/WinGet/Packages/Gyan.FFmpeg_Microsoft.Winget.Source_8wekyb3d8bbwe/ffmpeg-9.1-full_build/bin"
export PYTHONIOENCODING=utf-8
py="$LOCALAPPDATA/kromo3d-venv/Scripts/python.exe"
REF="/g/Meu Drive/Canais/Histórias Roblox/Referências"
A=analises/07-quadro-a-quadro
falhas=0
audio() {  # id arquivo pasta idioma
  "$py" ferramentas/audio_faixas.py "$(cygpath -w "$2")" $3/$1-audio --idioma $4 > $3/$1-audio-log.txt 2>&1
  case $? in
    0) echo "$1 audio pronto";;
    2) echo "$1 sem áudio na origem";;
    *) echo "$1 audio FALHOU (veja $3/$1-audio-log.txt)"; falhas=$((falhas+1));;
  esac
}
ryex=("$REF/ryex/"*.mp4); custki=("$REF/custki/"*/*.mp4)
[ $((${#ryex[@]} + ${#custki[@]})) -gt 0 ] || { echo "nenhum vídeo encontrado em $REF"; exit 1; }
i=0; for f in "${ryex[@]}"; do i=$((i+1)); audio r$i "$f" $A/ryex en; done
i=0; for f in "${custki[@]}"; do i=$((i+1)); audio c$i "$f" $A/custki pt; done
[ $falhas -eq 0 ] || { echo "$falhas vídeo(s) falharam: NÃO está tudo pronto"; exit 1; }
echo "todos os áudios medidos"
