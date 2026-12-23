#!/bin/sh
# Arma el corto entero: sonido, cuatro tramos de imagen en paralelo y unión. sh hacer.sh <salida.mp4>
cd "$(dirname "$0")"; b=../build
python3 sonido_pedo.py &
for i in 0 1 2 3; do python3 pedo.py tramo $b/t$i.mp4 $(python3 -c "print(29.7*$i/4, 29.7*($i+1)/4)") & done; wait
for i in 0 1 2 3; do echo "file 't$i.mp4'"; done > $b/l.txt
ffmpeg -v error -y -f concat -safe 0 -i $b/l.txt -i $b/pedo_mezcla.wav -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart "$1"
