#!/bin/zsh
# usage: anim_ep03.sh [pct] [shots...] -> ep04_palmas/bl_frames/eNN/
B=~/Applications/Blender.app/Contents/MacOS/Blender
O=~/Work/comedia-br/ep04_palmas/bl_frames; mkdir -p $O/logs
PCT=${1:-40}; shift
typeset -A N
T=(0 2.3 3.4 4.4 5.7 7.7 8.9 10.4 11.3 12.1 12.8 14.0 15.6 17.7 18.7 19.6 20.2 23.4 26.2 28.0 29.2)
for i in {1..20}; do N[c$(printf %02d $i)]=$(python3 -c "print(round((${T[$((i+1))]}-${T[$i]})*30))"); done
SH=($@); [ ${#SH} -eq 0 ] && SH=(c01 c02 c03 c04 c05 c06 c07 c08 c09 c10 c11 c12 c13 c14 c15 c16 c17 c18 c19 c20)
for s in $SH; do
  rm -rf $O/$s
  $B -b --python ~/Work/comedia-br/tools/bl/shot.py -- $s $O/$s $PCT ${N[$s]} > $O/logs/$s.log 2>&1
  c=$(ls $O/$s 2>/dev/null | wc -l | tr -d ' ')
  if [ "$c" = "${N[$s]}" ]; then echo "$s ok ($c)"; else echo "$s FAIL ($c/${N[$s]})"; grep -A12 Traceback $O/logs/$s.log | tail -6; fi
done
