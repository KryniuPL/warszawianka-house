#!/bin/bash
# Widoki z domem po ujednoliceniu kamienia. Uzycie: PY=<python z bpy> URZ=METAL ./render2.sh [szer wys probki]
cd "$(dirname "$0")"; W=${1:-1620}; H=${2:-1080}; S=${3:-400}; mkdir -p wynik
r(){ env $4 "$PY" dzialka3d.py $2 "$PWD/wynik/$1.png" $W $H $S $3 > "wynik/$1.log" 2>&1; echo "$1 $(grep '^czas' "wynik/$1.log")"; }
r ai-dzialka-1 wjazd .85; r ai-dzialka-2 zogrodu .85; r ai-dzialka-3 zrogu .85
r ai-ogrodzenie-1 frontnoc 1.15; r ai-ogrodzenie-2 front .85
r ai-altana-1 frontalt .85; r ai-altana-2 altpodworko .85
r ai-zatoczka-1 zpoludnia .85; r ai-zatoczka-2 zpodjazdu .85
r ai-basen-1 basen .9 "BAS=1"; r ai-basen-ogrod-1 lot .9 "BAS=1 OGP=1"
