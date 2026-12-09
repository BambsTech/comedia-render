#!/bin/zsh
# Run on the Mac:  ./render.sh ep26_elevador [CUTS_jonny.txt]
# Pushes changes, renders on GitHub, downloads only the MP4s to ~/Desktop.
set -e; cd ${0:A:h}; EP=$1; CUTS=${2:-CUTS_jonny.txt}
rsync -a --exclude bl_frames --exclude '*.mp4' --exclude '*.png' ~/Work/comedia-br/$EP/ $EP/
rsync -a ~/Work/comedia-br/tools/bl/ tools/bl/; rsync -a ~/Work/comedia-br/chars/ chars/
git add -A && git commit -qm "render $EP" || true; git push -q
gh workflow run render.yml -f episode=$EP -f cuts=$CUTS "${@:3}"; sleep 8
ID=$(gh run list -w render.yml -L1 --json databaseId -q '.[0].databaseId'); echo "run $ID"
# Wi-Fi drops are expected: every GitHub call retries until it works.
until gh run view $ID --json status -q .status 2>/dev/null | grep -q completed; do sleep 60; done
for t in {1..20}; do rm -rf /tmp/$EP-dl; gh run download $ID -n video -D /tmp/$EP-dl 2>/dev/null && break; echo "download failed, retry $t"; sleep 30; done
mkdir -p ~/Desktop/$EP-cloud && mv /tmp/$EP-dl/*.mp4 ~/Desktop/$EP-cloud/ && open ~/Desktop/$EP-cloud
