#!/bin/bash
# Mede quadro a quadro (imagem e áudio) as referências de 18/12/2026 e os nossos S09 e S10, lendo direto do Drive (G:), sem copiar.
export PYTHONIOENCODING=utf-8
py="$LOCALAPPDATA/kromo3d-venv/Scripts/python.exe"
REF="/g/Meu Drive/Canais/Histórias Roblox/Referências"; ENT="/g/Meu Drive/Canais/Histórias Roblox/Kromo entregas"
A=analises/08-loremaxing-itsguest
um() {  # canal id arquivo [idioma|sem-audio]
  "$py" ferramentas/quadro_a_quadro.py "$(cygpath -w "$3")" $A/$1/$2-quadros.csv > $A/$1/$2-log.txt 2>&1
  "$py" ferramentas/quadro_a_quadro.py --planos $A/$1/$2-quadros.csv $A/$1/$2-planos.csv >> $A/$1/$2-log.txt 2>&1
  [ "$4" != sem-audio ] && "$py" ferramentas/audio_faixas.py "$(cygpath -w "$3")" $A/$1/$2-audio --idioma $4 > $A/$1/$2-audio-log.txt 2>&1
  echo "$1/$2 pronto $(date +%H:%M)"
}
um loremaxing l1 "$(ls -d "$REF"/The*Leviathan*.mp4)" en
um itsguest g1 "$(ls -d "$REF"/Whirlpool*)" sem-audio
um kromo k09 "$ENT/2026-12-18-s09-ilha-final-1080p60.mp4" pt
um kromo k10 "$ENT/2026-12-17-s10-labirinto-ep1-final-1080p30.mp4" pt
