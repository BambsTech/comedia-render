#!/bin/zsh
# Render EP11 preview stills (40%) one at a time, then a contact sheet.
cd ~/Work/comedia-br; D=ep21_cadeira/stills; B=~/Applications/Blender.app/Contents/MacOS/Blender
for s in ${@:-v01 v02 v03 v04 v05 v06 v07 v08 v09 v10 v11 v12 v13}; do
  $B -b --python tools/bl/shot.py -- $s $PWD/$D/$s.png 40 > ep21_cadeira/bl_frames/logs/still_$s.log 2>&1 || echo "FAIL $s"
  grep -E "Error|Traceback" -A3 ep21_cadeira/bl_frames/logs/still_$s.log | head -8
done
ffmpeg -loglevel error -y -pattern_type glob -i "$D/v*.png" -vf "scale=216:-2,tile=7x2" -frames:v 1 $D/sheet.png
echo STILLS_DONE
