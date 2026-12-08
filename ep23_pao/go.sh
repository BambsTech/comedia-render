#!/bin/zsh
cd ~/Work/comedia-br
while pgrep -f "ep22_faixa/render_hq.sh|hq_go.sh" >/dev/null; do sleep 15; done
cd ep23_pao && caffeinate -i ./render_hq.sh
