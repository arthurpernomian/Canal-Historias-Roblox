#!/bin/bash
# Mede quadro a quadro (imagem e áudio) as referências de 18/12/2026 e os nossos S09 e S10, lendo direto do Drive (G:), sem copiar.
# Correção de 26/12/2026 (revisão A02; versão anterior em docs/metodo-anterior-2026-12-26/): arquivo exato (sem curinga
# que pega o arquivo errado), erro visível e "pronto" só quando deu certo. O Whirlpool inteiro e com som vale (ver medir-g1.sh).
set -uo pipefail
export PYTHONIOENCODING=utf-8
py="$LOCALAPPDATA/kromo3d-venv/Scripts/python.exe"
REF="/g/Meu Drive/Canais/Histórias Roblox/Referências"; ENT="/g/Meu Drive/Canais/Histórias Roblox/Kromo entregas"
A=analises/08-loremaxing-itsguest
falhas=0
um() {  # canal id arquivo idioma
  mkdir -p $A/$1
  [ -f "$3" ] || { echo "$1/$2 FALHOU: arquivo não existe: $3"; falhas=$((falhas+1)); return; }
  if "$py" ferramentas/quadro_a_quadro.py "$(cygpath -w "$3")" $A/$1/$2-quadros.csv > $A/$1/$2-log.txt 2>&1 \
     && "$py" ferramentas/quadro_a_quadro.py --planos $A/$1/$2-quadros.csv $A/$1/$2-planos.csv >> $A/$1/$2-log.txt 2>&1; then
    "$py" ferramentas/audio_faixas.py "$(cygpath -w "$3")" $A/$1/$2-audio --idioma $4 > $A/$1/$2-audio-log.txt 2>&1
    case $? in 0) echo "$1/$2 pronto $(date +%H:%M)";; 2) echo "$1/$2 pronto, mas o vídeo não tem áudio";;
      *) echo "$1/$2 imagem pronta, áudio FALHOU"; falhas=$((falhas+1));; esac
  else
    echo "$1/$2 FALHOU (veja $A/$1/$2-log.txt)"; falhas=$((falhas+1))
  fi
}
um loremaxing l1 "$REF/The Leviathan 🐉 [su5eeFEZFJc].mp4" en
um itsguest g1 "$REF/Whirlpool 🌀  #roblox  #viral  #shorts [sT745MzEEjQ].mp4" en
um kromo k09 "$ENT/2026-12-18-s09-ilha-final-1080p60.mp4" pt
um kromo k10 "$ENT/2026-12-17-s10-labirinto-ep1-final-1080p30.mp4" pt
[ $falhas -eq 0 ] || { echo "$falhas falha(s): NÃO está tudo pronto"; exit 1; }
echo "todos medidos"
