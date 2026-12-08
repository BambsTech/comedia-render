#!/bin/zsh
# usage: anim_ep03.sh [pct] [shots...] -> ep03_aceno/bl_frames/eNN/
B=~/Applications/Blender.app/Contents/MacOS/Blender
O=~/Work/comedia-br/ep03_aceno/bl_frames; mkdir -p $O/logs
PCT=${1:-40}; shift
typeset -A N
T=(0 1.4 2.2 4.0 6.9 8.0 10.2 11.5 13.6 14.6 16.6 17.8 19.1 20.4 22.2 23.6 25.4 26.3 27.4 28.8 29.8 30.8)
for i in {1..21}; do N[e$(printf %02d $i)]=$(python3 -c "print(round((${T[$((i+1))]}-${T[$i]})*30))"); done
SH=($@); [ ${#SH} -eq 0 ] && SH=(e01 e02 e03 e04 e05 e06 e07 e08 e09 e10 e11 e12 e13 e14 e15 e16 e17 e18 e19 e20 e21)
for s in $SH; do
  rm -rf $O/$s
  $B -b --python ~/Work/comedia-br/tools/bl/shot.py -- $s $O/$s $PCT ${N[$s]} > $O/logs/$s.log 2>&1
  c=$(ls $O/$s 2>/dev/null | wc -l | tr -d ' ')
  if [ "$c" = "${N[$s]}" ]; then echo "$s ok ($c)"; else echo "$s FAIL ($c/${N[$s]})"; grep -A12 Traceback $O/logs/$s.log | tail -6; fi
done
