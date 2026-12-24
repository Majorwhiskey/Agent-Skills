#!/usr/bin/env bash
# Copyright (c) SSS Defence Technologies Private Limited, Jigani, Bengaluru, India.
# All rights reserved.
#
# This file is the property of SSS Defence Technologies Private Limited.
# Possession or use of it, in whole or in part, is strictly forbidden without a
# written licence from SSS Defence Technologies Private Limited.
# Build a video: ./make.sh [storyboard] [music] [output name]
#   ./make.sh                                   the LIMEN edit
#   ./make.sh my_story music/other.mp3 my_promo  a new one
set -euo pipefail
cd "$(dirname "$0")"
SB=${1:-storyboard}; MUSIC=${2:-music/warrior.mp3}; NAME=${3:-LIMEN_hype_edit}
TOTAL=$(python3 -c "import $SB; print($SB.TOTAL)")
python3 "$SB.py" 0 "$TOTAL" out/video_only.mp4 2> >(grep -v "Broken pipe\|Error muxing\|Error submitting" >&2)
python3 sfx.py "$SB"
FADE=$(python3 -c "print(max(0, $TOTAL - 2.5))")
MS=$(python3 -c "import $SB; print(getattr($SB, 'MUSIC_START', 0))")
MV=$(python3 -c "import $SB; print(getattr($SB, 'MUSIC_GAIN', 0.9))")
# Music ducks about 9 dB under the narration track (out/narr.wav, silent if the storyboard has none).
ffmpeg -v error -y -i out/video_only.mp4 -i "$MUSIC" -i out/sfx.wav -i out/narr.wav -filter_complex \
  "[1:a]atrim=$MS:$(python3 -c "print($MS + $TOTAL)"),asetpts=PTS-STARTPTS,aresample=48000,volume=$MV,afade=t=out:st=$FADE:d=2.5[m0];\
[3:a]aresample=48000,asplit=2[v1][v2];[m0][v1]sidechaincompress=threshold=0.02:ratio=6:attack=40:release=400[m];\
[2:a]aresample=48000,volume=0.8[s];[m][s][v2]amix=inputs=3:normalize=0,alimiter=limit=0.95[a]" \
  -map 0:v -map "[a]" -c:v copy -c:a aac -b:a 256k -ar 48000 -shortest "out/${NAME}_1080p.mp4"
echo "out/${NAME}_1080p.mp4"
