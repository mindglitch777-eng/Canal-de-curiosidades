#!/bin/bash
# bash k/hacer.sh NN nombre : render completo + sonido -> NN/nombre.mp4
cd /tmp/v; node k/r.js $1 4 && python3 k/mezcla.py $1 && ffmpeg -v error -y -framerate 30 -i $1/f/%04d.jpg -i $1/mix.wav -c:v libx264 -preset medium -crf 22 -maxrate 6M -bufsize 12M -pix_fmt yuv420p -af loudnorm=I=-14:TP=-1.5 -ar 48000 -c:a aac -b:a 192k -shortest -movflags +faststart $1/$2.mp4 && ls -la $1/$2.mp4
