#!/bin/bash
# Áudio em faixas de todas as referências, lendo do Drive (G:). Os .wav temporários são apagados no fim de cada vídeo.
export PATH="$PATH:/c/Users/Pichau/AppData/Local/Microsoft/WinGet/Packages/Gyan.FFmpeg_Microsoft.Winget.Source_8wekyb3d8bbwe/ffmpeg-9.1-full_build/bin"
export PYTHONIOENCODING=utf-8
py="$LOCALAPPDATA/kromo3d-venv/Scripts/python.exe"
REF="/g/Meu Drive/Canais/Histórias Roblox/Referências"
A=analises/07-quadro-a-quadro
i=0
for f in "$REF/ryex/"*.mp4; do i=$((i+1))
  [ -f $A/ryex/r$i-audio/resumo.json ] && continue
  "$py" ferramentas/audio_faixas.py "$(cygpath -w "$f")" $A/ryex/r$i-audio --idioma en > $A/ryex/r$i-audio-log.txt 2>&1; echo "r$i audio"
done
i=0
for f in "$REF/custki/"*/*.mp4; do i=$((i+1))
  "$py" ferramentas/audio_faixas.py "$(cygpath -w "$f")" $A/custki/c$i-audio --idioma pt > $A/custki/c$i-audio-log.txt 2>&1; echo "c$i audio"
done
