#!/bin/zsh
# Render with a guard on Blender's real memory footprint (same as Activity Monitor): kill over 4 GB.
cd ~/Work/comedia-br/ep22_faixa
( while true; do top -l 1 -stats pid,command,mem | awk '$2=="Blender"{m=$3; v=m+0; if(m~/G/) v*=1024; if(m~/K/) v/=1024; if(v>4096) print $1}' | while read p; do kill -9 $p; echo "$(date +%T) KILLED blender over 4GB" >> bl_frames/logs/guard.log; done; sleep 3; done ) &
G=$!
caffeinate -i nice -n 10 ./render_hq.sh
kill $G
