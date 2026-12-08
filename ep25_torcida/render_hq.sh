#!/bin/zsh
# Detached EP25 HQ render: skips shots already complete, then assembles EP25_HQ_jonny.mp4.
cd ~/Work/comedia-br; D=ep25_torcida/bl_frames; B=~/Applications/Blender.app/Contents/MacOS/Blender; T=($(cat ep25_torcida/CUTS_jonny.txt))
for i in {1..13}; do
  s=a$(printf %02d $i); n=$(python3 -c "print(round((${T[$((i+1))]}-${T[$i]})*30))")
  [ -d $D/$s ] && [ $(ls $D/$s | wc -l) -ge $n ] && { echo "$s done"; continue; }
  rm -rf "${D:?}"/$s; SAMPLES=16 $B -b --python tools/bl/shot.py -- $s $PWD/$D/$s 75 $n > $D/logs/$s.log 2>&1; echo "$s $(ls $D/$s | wc -l)/$n"
done
(cd ep25_torcida && ./assemble_hq.sh) | tail -1
echo RENDER_FINISHED
