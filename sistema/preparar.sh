#!/bin/bash
# Deja lista una máquina nueva. Se puede correr las veces que haga falta.
set -e
python3 -c "import sherpa_onnx,numpy" 2>/dev/null || pip install -q sherpa-onnx numpy pytest 2>&1 | grep -v WARNING || true
D=/tmp/w/asr
if [ ! -f $D/sherpa-onnx-whisper-base/base-tokens.txt ]; then mkdir -p $D; curl -sfL https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models/sherpa-onnx-whisper-base.tar.bz2 | tar xj -C $D; fi
command -v ffmpeg >/dev/null || { echo "falta ffmpeg"; exit 1; }
node -e "require('playwright')" || { echo "falta playwright"; exit 1; }
echo listo
