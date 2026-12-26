#!/bin/bash
# Uso: bash producir.sh nombre [largo]   -> revisa, monta y vuelve a revisar. Si algo falla, no deja vídeo.
set -e; cd "$(dirname "$0")"; n=$1; [ "$2" = largo ] && export FORMATO=largo; mkdir -p videos
python3 -W ignore revisar.py episodios/$n.py
python3 -W ignore motor_video.py episodios/$n.py videos/$n.mp4
python3 -W ignore revisar.py episodios/$n.py videos/$n.mp4 || { rm -f videos/$n.mp4 publicacion/$n.json; exit 1; }
