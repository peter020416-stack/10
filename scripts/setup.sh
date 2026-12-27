#!/bin/bash
# 폰트와 작업 폴더(build/) 준비. 필요: ffmpeg, python3, npm, curl
set -euo pipefail
cd "$(dirname "$0")/.."
pip install -q numpy pillow opencv-python-headless
mkdir -p build/gm build/font && cd build
ln -sf ../videos/HI리커버리_체험단모집_릴스_v25.mp4 in.mp4
cp ../assets/hhr.png ../scripts/cuts.txt .
for w in Bold Medium Light; do
  curl -sfLo gm/$w.ttf https://raw.githubusercontent.com/fonts-archive/GmarketSans/main/GmarketSans$w.ttf
done
if [ "${1:-}" = all ]; then # v26, v27용 폰트
  G=https://raw.githubusercontent.com/google/fonts/main/ofl
  curl -sfLo font/nsk.ttf "$G/notoserifkr/NotoSerifKR%5Bwght%5D.ttf"
  curl -sfLo font/sans.ttf "$G/notosanskr/NotoSansKR%5Bwght%5D.ttf"
  (cd font && npm pack pretendard@1.3.9 >/dev/null && tar xzf pretendard-1.3.9.tgz)
fi
