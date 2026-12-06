#!/bin/bash
# Divide o vídeo 01 em parte 1 e parte 2 (o canal ainda não pode postar mais de 15 min).
# Parte 1: do começo até "O Vitório se virou e me pegou no meio do joinha." (14:45,95), o quadro
# congela com a microfonia e o aviso "CONTINUA NA PARTE 2".
# Parte 2: "Antes, na parte 1..." (5 falas da parte 1, como o "capítulo anterior" das novelas)
# e o vídeo a partir de "Ele berrou no microfone" (14:46,0) até o fim.
set -e
cd "$(dirname "$0")"
V=../video-01-1080p60.mp4
F=../../../ferramentas/fontes/LuckiestGuy-Regular.ttf
FX=../../efeitos/cache/2129.mp3
CORTE=885.95
ENC="-c:v libx264 -preset medium -crf 18 -pix_fmt yuv420p -r 60 -c:a aac -b:a 192k -ar 48000"
TXT="fontfile=$F:borderw=14:bordercolor=black:shadowcolor=black@0.7:shadowx=8:shadowy=10"

ffmpeg -v error -y -i $V -i $FX -filter_complex "\
[0:v]trim=0:$CORTE,setpts=PTS-STARTPTS,tpad=stop_mode=clone:stop_duration=5,\
drawtext=$TXT:fontcolor=white:text='CONTINUA NA':fontsize=120:x=(w-tw)/2:y=h*0.30:enable='gte(t,$CORTE+0.6)',\
drawtext=$TXT:fontcolor=0xC8FF3D:text='PARTE 2':fontsize=220:x=(w-tw)/2:y=h*0.42:enable='gte(t,$CORTE+0.6)'[v];\
[0:a]atrim=0:$CORTE,asetpts=PTS-STARTPTS,afade=t=out:st=885.55:d=0.4,apad=whole_dur=890.95[a0];\
[1:a]atrim=0:2,volume=-10dB,adelay=$(python3 -c "print(int($CORTE*1000))")|$(python3 -c "print(int($CORTE*1000))"),apad[fx];\
[a0][fx]amix=inputs=2:duration=first:normalize=0[a]" -map "[v]" -map "[a]" $ENC video-01-parte-1.mp4

CLIPS="302.55:307.20 506.30:509.50 531.05:535.80 769.25:772.60 883.15:885.95"
FILTRO=""; N=0; CAT=""
for c in $CLIPS; do a=${c%%:*}; b=${c##*:}; d=$(python3 -c "print(round($b-$a,3))")
  FILTRO="$FILTRO[0:v]trim=$a:$b,setpts=PTS-STARTPTS,eq=saturation=0.55:brightness=-0.03,fade=t=in:st=0:d=0.15,fade=t=out:st=$(python3 -c "print($d-0.15)"):d=0.15[v$N];[0:a]atrim=$a:$b,asetpts=PTS-STARTPTS,afade=t=in:d=0.12,afade=t=out:st=$(python3 -c "print($d-0.15)"):d=0.15[a$N];"
  CAT="$CAT[v$N][a$N]"; N=$((N+1)); done
ffmpeg -v error -y -i $V -filter_complex "$FILTRO\
${CAT}concat=n=$N:v=1:a=1[rv][ra];\
[rv]drawtext=$TXT:fontcolor=white:text='ANTES, NA PARTE 1...':fontsize=96:x=(w-tw)/2:y=h*0.07[rv2];\
[0:v]trim=start=886.0,setpts=PTS-STARTPTS[mv];[0:a]atrim=start=886.0,asetpts=PTS-STARTPTS,afade=t=in:d=0.2[ma];\
[rv2][ra][mv][ma]concat=n=2:v=1:a=1[v][a]" -map "[v]" -map "[a]" $ENC video-01-parte-2.mp4
for f in video-01-parte-1.mp4 video-01-parte-2.mp4; do ffprobe -v error -show_entries format=duration -of csv=p=0 $f; done
