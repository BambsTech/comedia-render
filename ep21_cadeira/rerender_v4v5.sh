#!/bin/zsh
cd ~/Work/comedia-br
while pgrep -f "ep21_cadeira/render_hq.sh" >/dev/null; do sleep 20; done
rm -rf ep21_cadeira/bl_frames/v04 ep21_cadeira/bl_frames/v05
./ep21_cadeira/render_hq.sh
echo RERENDER_DONE
