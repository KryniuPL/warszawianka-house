#!/bin/bash
# Ekran z sufitu, rzutnik i toaletka: światło układu z projektu i 5 ujęć. Użycie: PY=<python z bpy> URZ=METAL ./render8.sh
cd "$(dirname "$0")"; mkdir -p wynik/spacer
b(){ "$PY" spacer/bake.py $* > "wynik/spacer/$1_$2_$3.log" 2>&1; echo "$* $(grep -E '^(gotowe|średnie|karta)' "wynik/spacer/$1_$2_$3.log" | tr '\n' ' ')"; }
b p 1 VC 0 128; b p 1 LM 4096 64
for n in ai-sypialnia-projekt-1 ai-sypialnia-projekt-2 ai-sypialnia-projekt-4 ai-garderoba-pokoju-lewego-2; do "$PY" spacer/wnetrza.py $n 1620 1080 400 > "wynik/$n.log" 2>&1; grep '^czas' "wynik/$n.log"; done
"$PY" spacer/ekran.py wynik/ai-sypialnia-projekt-3.png 1620 1080 400 > wynik/ai-sypialnia-projekt-3.log 2>&1; grep "^czas" wynik/ai-sypialnia-projekt-3.log
