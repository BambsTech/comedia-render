#!/bin/zsh
# usage: render_all.sh [pct] [shots...]
B=~/Applications/Blender.app/Contents/MacOS/Blender
O=~/Work/comedia-br/${EP:-ep02_nome}/bl_stills
PCT=${1:-50}; shift
SH=(${@:-s01 s02 s03 s04 s05 s06 s07 s08 s09 s10 s11 s12 s13 s14 s15 s16 s17 s18})
for s in $SH; do
  $B -b --python ~/Work/comedia-br/tools/bl/shot.py -- $s $O/$s.png $PCT > $O/logs/$s.log 2>&1
  if [ -f $O/$s.png ] && ! grep -q "Traceback" $O/logs/$s.log; then echo "$s ok"; else echo "$s FAIL"; grep -A12 Traceback $O/logs/$s.log | tail -6; fi
done
