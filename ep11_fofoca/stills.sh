#!/bin/zsh
# Render EP11 preview stills (40%) one at a time, then a contact sheet.
cd ~/Work/comedia-br; D=ep11_fofoca/stills; B=~/Applications/Blender.app/Contents/MacOS/Blender
for s in ${@:-f01 f02 f03 f04 f05 f06 f07 f08 f09 f10 f11 f12 f13}; do
  $B -b --python tools/bl/shot.py -- $s $PWD/$D/$s.png 40 > ep11_fofoca/bl_frames/logs/still_$s.log 2>&1 || echo "FAIL $s"
  grep -E "Error|Traceback" -A3 ep11_fofoca/bl_frames/logs/still_$s.log | head -8
done
ffmpeg -loglevel error -y -pattern_type glob -i "$D/f*.png" -vf "scale=216:-2,tile=7x2" -frames:v 1 $D/sheet.png
echo STILLS_DONE
