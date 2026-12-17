# r.sh LUGAR TEMPOS [RES]: fotos de prova, com erro na tela e folha pronta
BL="/c/Program Files/Blender Foundation/Blender 5.3/blender.exe"; R="C:/Users/Pichau/Desktop/Projetos/Kromo3D/render-s10"
cd "$(dirname "$0")"; mkdir -p "$R/fotos"
"$BL" -b --python ${4:-historia.py} -- $R/fotos --lugar $1 --tempos $2 --res ${3:-405x720} --amostras 16 > $R/f-$1.log 2>&1
grep -E "^[A-Za-z]*Error|Traceback|total" $R/f-$1.log; grep -B1 -A1 -E "s10-labirinto.*line" $R/f-$1.log | tail -12
F=""; for t in ${2//,/ }; do F="$F $(python -c "print('$R/fotos/t%06.2f.png'%((round($t*30))/30))")"; done
/c/Users/Pichau/AppData/Local/kromo3d-venv/Scripts/python.exe C:/Users/Pichau/Desktop/Projetos/Kromo3D/render-s09/folha.py $R/f-$1.jpg 8 250 $F
