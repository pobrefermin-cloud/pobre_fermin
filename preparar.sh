#!/bin/bash
# Instala lo necesario y descarga la voz (unos 130 MB). Solo hace falta una vez por sesión.
set -e; cd "$(dirname "$0")"
pip install --break-system-packages -q cairocffi numpy sherpa-onnx 2>&1 | grep -i "^error" || true
if [ ! -f voz/voice.bin ]; then
  curl -sfL -o /tmp/voz.tbz https://github.com/k2-fsa/sherpa-onnx/releases/download/tts-models/sherpa-onnx-supertonic-3-tts-int8-2026-05-11.tar.bz2
  mkdir -p voz && tar xjf /tmp/voz.tbz -C voz --strip-components=1
fi
fc-list | grep -q "Comic Relief" || { echo "ERROR: falta la fuente Comic Relief"; exit 1; }
echo listo
