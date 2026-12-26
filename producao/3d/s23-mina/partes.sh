#!/bin/bash
# S23: render em partes (a cidade só nos planos dela), duas filas ao mesmo tempo (o PC tem 16 GB).
# Uso: bash partes.sh SAIDA RES QPS AMOSTRAS   (ex.: bash partes.sh C:/.../esboco 360x640 15 6)
SAI=$1; RES=$2; QPS=$3; AM=$4
BL="/c/Program Files/Blender Foundation/Blender 5.3/blender.exe"
cd "$(dirname "$0")"
G1="P29 procurou a cidade inteira,P33 a cidade toda sentou,P36 o juca falso levantou,P41 uma luz acendeu,P44 as lanternas apagando,P52 todo mundo olhou pra mim"
G2="P01 a crianca some,P02 devolve duas,P03 uma de verdade,P04 so fica com uma,P05 dois do meu irmao,P06 macacao velho,P07 capacete com lanterna,P08 o dobro do meu pai,P09 ninguem viu o rosto,P10 cega quem olha"
G3="P20 o ultimo segundo,P25 o ganso,P26 entrou na frente com um galho,P27 ganso eu resolvo,P30 o bone na entrada,P31 a cidade acendeu,P32 so sai de madrugada,P34 nao soltou o bone,P35 quem escolhe e voce,P37 ate a cintura no escuro,P38 puxou ele de volta,P39 quer voltar pra casa dele,P40 nao erra igual eu"
G4="P42 andou pelos trilhos,P43 veio na nossa direcao,P45 o capacete apareceu,P46 na mao esquerda o nilo,P47 na mao direita o nilo,P48 caiu de joelho,P49 como voce se perdeu,P50 eu tropecei,P51 eu nao lembro,P53 ele me abracou,P54 nosso segredo,P55 de mao dada com o minerador"
G5="P56 voce salvou o seu irmao,P57 nao tropecou,P58 a gente brigou,P59 eu empurrei ele no tunel,P60 eu entreguei ele,P61 me chamou na boca da mina,P62 onde eu tropecei,P63 duas maozinhas,P64 aqui"
mkdir -p "$SAI"
roda() {   # fila nome lugar [planos]
  local fila=$1 nome=$2 lugar=$3 pl=$4
  if [ -n "$pl" ]; then
    FILA=$fila "$BL" -b --python historia23.py -- "$SAI" --lugar $lugar --planos "$pl" --res $RES --qps $QPS --amostras $AM > "$SAI/log-$nome.txt" 2>&1
  else
    FILA=$fila "$BL" -b --python historia23.py -- "$SAI" --lugar $lugar --res $RES --qps $QPS --amostras $AM > "$SAI/log-$nome.txt" 2>&1
  fi
  echo "$nome: $(grep 'total:' "$SAI/log-$nome.txt") $(grep 'CONTATO' "$SAI/log-$nome.txt")"
}
( roda a g1 mina "$G1"; roda a g3 mina "$G3"; roda a dentro dentro ) &
sleep 60
( roda b g2 mina "$G2"; roda b g4 mina "$G4"; roda b g5 mina "$G5"; roda b neve neve ) &
wait
echo FIM
