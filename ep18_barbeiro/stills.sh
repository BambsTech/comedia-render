#!/bin/zsh
# Render EP11 preview stills (40%) one at a time, then a contact sheet.
cd ~/Work/comedia-br; D=ep18_barbeiro/stills; B=~/Applications/Blender.app/Contents/MacOS/Blender
for s in ${@:-g01 g02 g03 g04 g05 g06 g07 g08 g09 g10 g11 g12}; do
  $B -b --python tools/bl/shot.py -- $s $PWD/$D/$s.png 40 > ep18_barbeiro/bl_frames/logs/still_$s.log 2>&1 || echo "FAIL $s"
  grep -E "Error|Traceback" -A3 ep18_barbeiro/bl_frames/logs/still_$s.log | head -8
done
ffmpeg -loglevel error -y -pattern_type glob -i "$D/r*.png" -vf "scale=216:-2,tile=8x2" -frames:v 1 $D/sheet.png
echo STILLS_DONE
