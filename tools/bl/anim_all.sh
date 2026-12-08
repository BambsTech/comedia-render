#!/bin/zsh
# usage: anim_all.sh [pct] [shots...]  -> ep02_nome/bl_frames/sNN/0000.png
B=~/Applications/Blender.app/Contents/MacOS/Blender
O=~/Work/comedia-br/ep02_nome/bl_frames; mkdir -p $O/logs
PCT=${1:-50}; shift
typeset -A N
T=(0 1.9 3.5 5.3 6.6 7.7 11.2 13.3 15.9 17.4 18.3 19.0 20.8 23.1 24.8 27.3 28.2 29.6 30.93)
for i in {1..18}; do N[s$(printf %02d $i)]=$(python3 -c "print(round((${T[$((i+1))]}-${T[$i]})*30))"); done
SH=($@); [ ${#SH} -eq 0 ] && SH=(s01 s02 s03 s04 s05 s06 s07 s08 s09 s10 s11 s12 s13 s14 s15 s16 s17 s18)
for s in $SH; do
  rm -rf $O/$s
  $B -b --python ~/Work/comedia-br/tools/bl/shot.py -- $s $O/$s $PCT ${N[$s]} > $O/logs/$s.log 2>&1
  c=$(ls $O/$s 2>/dev/null | wc -l | tr -d ' ')
  if [ "$c" = "${N[$s]}" ]; then echo "$s ok ($c frames)"; else echo "$s FAIL ($c/${N[$s]})"; grep -A12 Traceback $O/logs/$s.log | tail -6; fi
done
