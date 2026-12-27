#!/bin/bash
# v28: 인트로 + 배지 교체. 결과: build/v28.mp4
set -euo pipefail
cd "$(dirname "$0")/../build"
python3 ../scripts/v28_intro.py
ffmpeg -v error -y -i intro.mp4 -i in.mp4 -loop 1 -framerate 30 -i badge.png -filter_complex "[1:v]settb=1/30[m];[2:v]format=rgba[b];[m][b]overlay=x='if(lt(t,41.32),0,-350*pow((t*30-1239)/5.5,1.7))':y=0:enable='lt(t,41.49)':shortest=1:format=yuv420,format=yuv420p,settb=1/30,setsar=1[mm];[0:v]settb=1/30,setsar=1,format=yuv420p[i];[i][mm]xfade=transition=fade:duration=0.3:offset=3.3,format=yuv420p[v]" -map "[v]" -r 30 -c:v libx264 -preset fast -crf 15 -colorspace smpte170m -color_trc bt709 -color_primaries bt709 -color_range tv -movflags +faststart v28.mp4
