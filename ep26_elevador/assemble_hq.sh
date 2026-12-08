#!/bin/zsh
# EP26: frames cut to CUTS_jonny.txt, PT-BR captions, voice+SFX mix.
cd ~/Work/comedia-br/ep26_elevador; T=($(cat CUTS_jonny.txt)); L=bl_frames/list_jonny.txt; : > $L
for i in {1..13}; do
  s=d$(printf %02d $i); N=$(python3 -c "print(round((${T[$((i+1))]}-${T[$i]})*30))")
  F=($(ls bl_frames/$s/*.png | sort)); k=0
  while [ $k -lt $N ]; do j=$(( k < ${#F} ? k+1 : ${#F} )); echo "file '$PWD/${F[$j]}'" >> $L; echo "duration 0.0333333" >> $L; k=$((k+1)); done
done
A=audio/mix_jonny.wav; [ -f $A ] || A=audio/sfx_real.wav
ffmpeg -loglevel error -y -f concat -safe 0 -i $L -i $A -filter_complex \
 "[0:v]fps=30,scale=1080:1920:flags=lanczos,format=yuv420p,ass=captions_ptbr.ass:fontsdir=/System/Library/Fonts/Supplemental[v]" \
 -map "[v]" -map 1:a -c:v libx264 -crf 14 -preset slow -c:a aac -b:a 192k -shortest EP26_HQ_jonny.mp4 2>&1 | grep -v Fontconfig
ls -la EP26_HQ_jonny.mp4
ffmpeg -loglevel error -y -i EP26_HQ_jonny.mp4 -c:v libx264 -crf 24 -preset fast -c:a aac -b:a 128k EP26_phone.mp4 && cp EP26_phone.mp4 ~/Desktop/
