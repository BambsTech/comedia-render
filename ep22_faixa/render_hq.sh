#!/bin/zsh
# Detached EP22 HQ render: skips shots already complete, then assembles EP22_HQ_jonny.mp4.
cd ~/Work/comedia-br; D=ep22_faixa/bl_frames; B=~/Applications/Blender.app/Contents/MacOS/Blender; T=($(cat ep22_faixa/CUTS_jonny.txt))
for i in {1..12}; do
  s=y$(printf %02d $i); n=$(python3 -c "print(round((${T[$((i+1))]}-${T[$i]})*30))")
  [ -d $D/$s ] && [ $(ls $D/$s | wc -l) -ge $n ] && { echo "$s done"; continue; }
  rm -rf "${D:?}"/$s; SAMPLES=16 $B -b --python tools/bl/shot.py -- $s $PWD/$D/$s 75 $n > $D/logs/$s.log 2>&1; echo "$s $(ls $D/$s | wc -l)/$n"
done
(cd ep22_faixa && ./assemble_hq.sh) | tail -1
echo RENDER_FINISHED
