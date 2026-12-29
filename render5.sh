#!/bin/bash
# Rzutnik pod sufitem: światło układu z projektu i jedno ujęcie. Użycie: PY=<python z bpy> URZ=METAL ./render5.sh
cd "$(dirname "$0")"; mkdir -p wynik/spacer
b(){ "$PY" spacer/bake.py $* > "wynik/spacer/$1_$2_$3.log" 2>&1; echo "$* $(grep -E '^(gotowe|średnie|karta)' "wynik/spacer/$1_$2_$3.log" | tr '\n' ' ')"; }
b p 2 LM 2048 128; b p 2 VC 0 128; b p 1 VC 0 128; b p 1 LM 4096 64
n=ai-sypialnia-projekt-2; "$PY" spacer/wnetrza.py $n 1620 1080 400 > "wynik/$n.log" 2>&1; grep '^czas' "wynik/$n.log"
