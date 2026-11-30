#!/usr/bin/env bash
# Folha de revisao do video inteiro + checagens objetivas.
# uso: review_sheet.sh video.mp4 [fps=3]
set -euo pipefail
V="$1"; F="${2:-3}"; O="${V%.*}_sheet.jpg"
W=$(ffprobe -v error -select_streams v:0 -show_entries stream=width -of csv=p=0 "$V")
if [ "$W" -gt 1500 ]; then S=320; C=6; else S=180; C=10; fi
ffmpeg -y -loglevel error -i "$V" -vf "fps=$F,scale=$S:-1,tile=${C}x10" "$O"
echo "sheet: $O (celulas pretas no fim podem ser sobra da grade)"
echo -n "blackdetect: "; ffmpeg -i "$V" -vf blackdetect=d=0.1:pix_th=0.1 -an -f null - 2>&1 | grep -c black_start || true
ffmpeg -i "$V" -af ebur128 -f null - 2>&1 | grep -A1 Integrated | tail -1 || true
