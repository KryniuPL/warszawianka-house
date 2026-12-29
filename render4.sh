#!/bin/bash
# Pokoje z pojedynczym łóżkiem i sypialnia z rzutnikiem: światło do spaceru i 7 wizualizacji. Użycie: PY=<python z bpy> URZ=METAL ./render4.sh
cd "$(dirname "$0")"; mkdir -p wynik/spacer
b(){ "$PY" spacer/bake.py $* > "wynik/spacer/$1_$2_$3.log" 2>&1; echo "$* $(grep -E '^(gotowe|średnie|karta)' "wynik/spacer/$1_$2_$3.log" | tr '\n' ' ')"; }
b p 2 LM 2048 128; b p 2 VC 0 128; b p 1 VC 0 128; b b 1 VC 0 128; b p 1 LM 4096 64; b b 1 LM 4096 64
for n in ai-sypialnia-projekt-1 ai-sypialnia-projekt-2 ai-pokoj-z-balkonem-1 ai-pokoj-nad-wejsciem-1 ai-pokoj-nad-wejsciem-2 ai-pokoj-prawy-1 ai-pokoj-lewy-1; do "$PY" spacer/wnetrza.py $n 1620 1080 400 > "wynik/$n.log" 2>&1; grep '^czas' "wynik/$n.log"; done
