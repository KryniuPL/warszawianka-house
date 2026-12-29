#!/bin/bash
# Światło do spaceru 3D i wizualizacje wnętrz. Użycie: PY=<python z bpy> URZ=METAL ./render3.sh
cd "$(dirname "$0")"; mkdir -p wynik/spacer
b(){ "$PY" spacer/bake.py $* > "wynik/spacer/$1_$2_$3.log" 2>&1; echo "$* $(grep -E '^(gotowe|średnie)' "wynik/spacer/$1_$2_$3.log" | tr '\n' ' ')"; }
b p 2 LM 2048 128; b p 2 VC 0 128; b p 1 VC 0 128; b b 1 VC 0 128; b p 1 LM 4096 64; b b 1 LM 4096 64
for n in ai-pokoj-nad-wejsciem-1 ai-pokoj-nad-wejsciem-2 ai-hol-projekt-1 ai-pokoj-lewy-projekt-1 ai-strych-1 ai-strych-2; do "$PY" spacer/wnetrza.py $n 1620 1080 400 > "wynik/$n.log" 2>&1; grep '^czas' "wynik/$n.log"; done
