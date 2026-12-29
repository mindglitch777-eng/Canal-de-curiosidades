#!/bin/bash
# bash k/hoja.sh NN n : hoja de control
cd /tmp/v; D=$(python3 -c "import json;print(json.load(open('$1/w.json'))['d'])"); node k/r.js $1 4 0:$D:$2; cd $1; ffmpeg -v error -y -i t/%04d.jpg -vf "scale=200:-1,tile=10x$((($2+9)/10))" -frames:v 1 s.jpg
