#!/bin/zsh
# usage: anim_ep.sh <epdir> <prefix> <pct> "<cut times>"  -> <epdir>/bl_frames/<prefix>NN/ ; then cuts <epdir>_anim_overnight.mp4
B=~/Applications/Blender.app/Contents/MacOS/Blender
R=~/Work/comedia-br; D=$1; P=$2; PCT=$3; T=(${=4})
O=$R/$D/bl_frames; mkdir -p $O/logs
n=$(( ${#T} - 1 )); L=$O/list.txt; : > $L
for i in {${START:-1}..$n}; do
  s=$P$(printf %02d $i); N=$(python3 -c "print(round((${T[$((i+1))]}-${T[$i]})*30))")
  rm -rf $O/$s
  $B -b --python $R/tools/bl/shot.py -- $s $O/$s $PCT $N > $O/logs/$s.log 2>&1
  c=$(ls $O/$s 2>/dev/null | wc -l | tr -d ' ')
  if [ "$c" = "$N" ]; then echo "$s ok ($c)"; else echo "$s FAIL ($c/$N)"; grep -A12 Traceback $O/logs/$s.log | tail -6; fi
  for f in $O/$s/*.png(N); do echo "file '$f'" >> $L; echo "duration 0.0333333" >> $L; done
done
ffmpeg -loglevel error -y -f concat -safe 0 -i $L -i $( [ -f $R/$D/audio/vo_temp_v1_mix.mp3 ] && echo $R/$D/audio/vo_temp_v1_mix.mp3 || echo $R/$D/audio/vo_temp_v1.mp3 ) -vf "fps=30,scale=1080:1920:flags=lanczos,format=yuv420p" -c:v libx264 -crf 18 -c:a aac -shortest $R/$D/${D}_anim_overnight.mp4
echo "cut $D $(date)"
