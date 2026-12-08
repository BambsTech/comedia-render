#!/bin/zsh
cd ~/Work/comedia-br
sleep 60
while pgrep -f "render_hq.sh|hq_go.sh|ep23_pao/go.sh" >/dev/null; do sleep 15; done
cd ep24_blitz && caffeinate -i ./render_hq.sh
