#!/bin/bash
# Mede de novo o Whirlpool (its guest), agora o arquivo inteiro e com som (chegou ao Drive em 18/12/2026, 15h35).
# 26/12/2026: o medir.sh corrigido já mede o Whirlpool inteiro e com som; este arquivo fica só como histórico.
export PYTHONIOENCODING=utf-8
py="$LOCALAPPDATA/kromo3d-venv/Scripts/python.exe"
REF="/g/Meu Drive/Canais/Histórias Roblox/Referências"
A=analises/08-loremaxing-itsguest
f="$(ls -d "$REF"/Whirlpool*.mp4)"
"$py" ferramentas/quadro_a_quadro.py "$(cygpath -w "$f")" $A/itsguest/g1-quadros.csv > $A/itsguest/g1-log.txt 2>&1
"$py" ferramentas/quadro_a_quadro.py --planos $A/itsguest/g1-quadros.csv $A/itsguest/g1-planos.csv >> $A/itsguest/g1-log.txt 2>&1
"$py" ferramentas/audio_faixas.py "$(cygpath -w "$f")" $A/itsguest/g1-audio --idioma en > $A/itsguest/g1-audio-log.txt 2>&1
echo "g1 pronto $(date +%H:%M)"
