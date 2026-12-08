#!/bin/zsh
# Re-cut existing preview frames to the Jonny voice timing (CUTS_jonny.txt), hold last frame if a shot is short.
cd ~/Work/comedia-br/ep18_barbeiro; T=($(cat CUTS_jonny.txt)); L=bl_frames/list_jonny.txt; : > $L
for i in {1..15}; do
  s=r$(printf %02d $i); N=$(python3 -c "print(round((${T[$((i+1))]}-${T[$i]})*30))")
  F=($(ls bl_frames/$s/*.png | sort)); k=0
  while [ $k -lt $N ]; do j=$(( k < ${#F} ? k+1 : ${#F} )); echo "file '$PWD/${F[$j]}'" >> $L; echo "duration 0.0333333" >> $L; k=$((k+1)); done
done
ffmpeg -loglevel error -y -f concat -safe 0 -i $L -i audio/mix_jonny.wav -vf "fps=30,scale=1080:1920:flags=lanczos,format=yuv420p,ass=captions_ptbr.ass:fontsdir=/System/Library/Fonts/Supplemental" -c:v libx264 -crf 16 -preset slow -c:a aac -b:a 192k -shortest EP18_HQ_jonny.mp4 2>&1 | grep -v Fontconfig
ls -la EP18_HQ_jonny.mp4
