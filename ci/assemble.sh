#!/bin/bash
# Usage: ci/assemble.sh <ep_dir> <cuts_file> <out_name>   (frames already in <ep_dir>/bl_frames/dNN)
set -e; EP=$1; CUTS=$2; OUT=$3; cd "$EP"
T=($(cat $CUTS)); PF=d; [ -f PREFIX ] && PF=$(cat PREFIX); L=$PWD/list.txt; : > $L
for ((i=1;i<${#T[@]};i++)); do
  s=$PF$(printf %02d $i); N=$(python3 -c "print(round((${T[$i]}-${T[$((i-1))]})*30))")
  [ -d bl_frames/$s ] || { echo "skip $s"; continue; }
  F=($(ls bl_frames/$s/*.png | sort)); for ((k=0;k<N;k++)); do j=$(( k < ${#F[@]} ? k : ${#F[@]}-1 ))
  echo "file '$PWD/${F[$j]}'" >> $L; echo "duration 0.0333333" >> $L; done
done
A=audio/mix_jonny.wav; [ -f $A ] || A=audio/sfx_real.wav
ffmpeg -loglevel error -y -f concat -safe 0 -i $L -i $A -filter_complex \
 "[0:v]fps=30,scale=1080:1920:flags=lanczos,format=yuv420p,ass=captions_ptbr.ass:fontsdir=$GITHUB_WORKSPACE/fonts[v]" \
 -map "[v]" -map 1:a -c:v libx264 -crf 14 -preset slow -c:a aac -b:a 192k -shortest "$OUT"
ls -la "$OUT"
