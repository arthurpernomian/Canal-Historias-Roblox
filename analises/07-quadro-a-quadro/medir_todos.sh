#!/bin/bash
# Mede quadro a quadro os vídeos de referência lendo direto do Drive (G:), sem copiar.
# Correção de 26/12/2026 (revisão A02; versão anterior em docs/metodo-anterior-2026-12-26/): para no primeiro erro,
# exige pelo menos um vídeo e só diz "pronto" quando o vídeo foi medido de verdade (senão diz FALHOU e o motivo está no log).
set -uo pipefail
shopt -s nullglob
export PATH="$PATH:/c/Users/Pichau/AppData/Local/Microsoft/WinGet/Packages/Gyan.FFmpeg_Microsoft.Winget.Source_8wekyb3d8bbwe/ffmpeg-9.1-full_build/bin"
export PYTHONIOENCODING=utf-8
py="$LOCALAPPDATA/kromo3d-venv/Scripts/python.exe"
REF="/g/Meu Drive/Canais/Histórias Roblox/Referências"
A=analises/07-quadro-a-quadro
mkdir -p $A/ryex $A/custki
falhas=0
medir() {  # id arquivo pasta
  if "$py" ferramentas/quadro_a_quadro.py "$(cygpath -w "$2")" $3/$1-quadros.csv > $3/$1-log.txt 2>&1 \
     && "$py" ferramentas/quadro_a_quadro.py --planos $3/$1-quadros.csv $3/$1-planos.csv >> $3/$1-log.txt 2>&1 \
     && [ -s $3/$1-planos.csv ]; then
    echo "$1 pronto"
  else
    echo "$1 FALHOU (veja $3/$1-log.txt)"; falhas=$((falhas+1))
  fi
}
ryex=("$REF/ryex/"*.mp4); custki=("$REF/custki/"*/*.mp4)
[ ${#ryex[@]} -gt 0 ] || { echo "nenhum vídeo em $REF/ryex"; exit 1; }
[ ${#custki[@]} -gt 0 ] || { echo "nenhum vídeo em $REF/custki"; exit 1; }
i=0; : > $A/ryex/nomes.txt
for f in "${ryex[@]}"; do i=$((i+1)); echo "r$i = $(basename "$f")" >> $A/ryex/nomes.txt; medir r$i "$f" $A/ryex; done
i=0; : > $A/custki/nomes.txt
for f in "${custki[@]}"; do i=$((i+1)); echo "c$i = $(basename "$f")" >> $A/custki/nomes.txt; medir c$i "$f" $A/custki; done
[ $falhas -eq 0 ] || { echo "$falhas vídeo(s) falharam: NÃO está tudo pronto"; exit 1; }
echo "todos medidos"
