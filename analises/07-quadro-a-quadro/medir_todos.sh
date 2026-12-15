#!/bin/bash
# Mede quadro a quadro os vídeos de referência lendo direto do Drive (G:), sem copiar.
export PATH="$PATH:/c/Users/Pichau/AppData/Local/Microsoft/WinGet/Packages/Gyan.FFmpeg_Microsoft.Winget.Source_8wekyb3d8bbwe/ffmpeg-9.1-full_build/bin"
export PYTHONIOENCODING=utf-8
py="$LOCALAPPDATA/kromo3d-venv/Scripts/python.exe"
REF="/g/Meu Drive/Canais/Histórias Roblox/Referências"
A=analises/07-quadro-a-quadro
i=0
for f in "$REF/ryex/"*.mp4; do i=$((i+1))
  "$py" ferramentas/quadro_a_quadro.py "$(cygpath -w "$f")" $A/ryex/r$i-quadros.csv > $A/ryex/r$i-log.txt 2>&1
  "$py" ferramentas/quadro_a_quadro.py --planos $A/ryex/r$i-quadros.csv $A/ryex/r$i-planos.csv >> $A/ryex/r$i-log.txt 2>&1
  echo "r$i pronto"
done
i=0; : > $A/custki/nomes.txt
for f in "$REF/custki/"*/*.mp4; do i=$((i+1))
  echo "c$i = $(basename "$f")" >> $A/custki/nomes.txt
  "$py" ferramentas/quadro_a_quadro.py "$(cygpath -w "$f")" $A/custki/c$i-quadros.csv > $A/custki/c$i-log.txt 2>&1
  "$py" ferramentas/quadro_a_quadro.py --planos $A/custki/c$i-quadros.csv $A/custki/c$i-planos.csv >> $A/custki/c$i-log.txt 2>&1
  echo "c$i pronto"
done
