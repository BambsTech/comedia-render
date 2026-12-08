#!/bin/zsh
# Render EP11 preview stills (40%) one at a time, then a contact sheet.
cd ~/Work/comedia-br; D=ep22_faixa/stills; B=~/Applications/Blender.app/Contents/MacOS/Blender
for s in ${@:-y01 y02 y03 y04 y05 y06 y07 y08 y09 y10 y11 y12}; do
  $B -b --python tools/bl/shot.py -- $s $PWD/$D/$s.png 40 > ep22_faixa/bl_frames/logs/still_$s.log 2>&1 || echo "FAIL $s"
  grep -E "Error|Traceback" -A3 ep22_faixa/bl_frames/logs/still_$s.log | head -8
done
ffmpeg -loglevel error -y -pattern_type glob -i "$D/y*.png" -vf "scale=216:-2,tile=6x2" -frames:v 1 $D/sheet.png
echo STILLS_DONE
