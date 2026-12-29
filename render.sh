#!/bin/bash
# Uzycie: PY=<python z bpy> URZ=METAL ./render.sh [szer wys probki]
cd "$(dirname "$0")"; W=${1:-1620}; H=${2:-1080}; S=${3:-400}; mkdir -p wynik
r(){ env $3 "$PY" dzialka3d.py $2 "$PWD/wynik/$1.png" $W $H $S .9 > "wynik/$1.log" 2>&1; echo "$1 $(grep '^czas' "wynik/$1.log")"; }
r ai-basen-1 basen "BAS=1"
r ai-basen-2 ztarasu "BAS=1"
r ai-ogrod-1 krag "OGP=1"
r ai-ogrod-2 sciezka "OGP=1"
r ai-basen-ogrod-1 lot "BAS=1 OGP=1"
r ai-basen-ogrod-2 ztarasu "BAS=1 OGP=1"
