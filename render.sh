#!/bin/zsh
# Run on the Mac:  ./render.sh ep26_elevador [CUTS_jonny.txt]
# Pushes changes, renders on GitHub, downloads only the MP4s to ~/Desktop.
set -e; cd ${0:A:h}; EP=$1; CUTS=${2:-CUTS_jonny.txt}
rsync -a --exclude bl_frames --exclude '*.mp4' --exclude '*.png' ~/Work/comedia-br/$EP/ $EP/
rsync -a ~/Work/comedia-br/tools/bl/ tools/bl/
git add -A && git commit -qm "render $EP" || true; git push -q
gh workflow run render.yml -f episode=$EP -f cuts=$CUTS; sleep 8
ID=$(gh run list -w render.yml -L1 --json databaseId -q '.[0].databaseId'); echo "run $ID"
gh run watch $ID --exit-status >/dev/null && gh run download $ID -n video -D ~/Desktop/$EP-cloud && open ~/Desktop/$EP-cloud
