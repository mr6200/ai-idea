#!/usr/bin/env bash
# Rebuild the change-blindness Short (뇌의 비밀 3화) end to end:
# test pictures (prep_images.py, from the picked Seedream stills) -> timeline -> HyperFrames project (../hf) -> narration (Google TTS) -> earshot sounds -> mix -> thumbnail
# -> HyperFrames render (silent) -> thumbnail intro 1.5 s + soundtrack, loudness-normalised MP4.
set -euo pipefail
MODE="${1:-}"
cd "$(dirname "$0")"

python3 prep_images.py
python3 timeline.py
python3 gen_narration.py >/dev/null   # first pass caches the clips so timeline.py can time from them
python3 timeline.py
python3 gen_hf.py
python3 gen_narration.py   # Google Cloud TTS (GOOGLE_TTS_API_KEY); cached in tts/
mkdir -p sfx
for p in "whoosh/airy whoosh" "tick/glass tick" "success/fifth correct" "success/triad reveal" "delete/drop wrong" \
         "pop/mouth pop" "next/step click" "bed/playful bed" "stopwatch/tick stopwatch"; do
  read -r id name <<<"$p"; [ -f "sfx/$name.wav" ] || earshot make --sound "$id" -o "sfx/$name.wav" >/dev/null
done
python3 mix.py
NODE_PATH=$(npm root -g) python3 gen_thumbnail.py

mkdir -p ../video
if [ "$MODE" = "--render" ]; then
  (cd ../hf && hyperframes check --json > ../build/check.log 2>&1 || true)
  [ -f ../video/raw.mp4 ] || (cd ../hf && hyperframes render --output ../video/raw.mp4 </dev/null)
  INTRO=1.5   # (user request, 2026-11-05) seconds of thumbnail before the video
  ffmpeg -v error -y -i ../video/raw.mp4 -i audio.wav \
    -loop 1 -framerate 30 -t "$INTRO" -i ../thumbnail/thumbnail.png \
    -f lavfi -t "$INTRO" -i anullsrc=r=48000:cl=stereo \
    -filter_complex "[2:v]scale=1080:1920,setsar=1,fps=30,format=yuv420p[iv];[0:v]setsar=1,fps=30,format=yuv420p[mv];\
[1:a]aformat=sample_rates=48000:channel_layouts=stereo[ma];[iv][3:a][mv][ma]concat=n=2:v=1:a=1[v][a0];\
[a0]loudnorm=I=-14:TP=-1.5:LRA=11,volume=1.8dB,alimiter=limit=0.84:level=false[a]" \
    -map "[v]" -map "[a]" -c:v libx264 -profile:v main -level 4.1 -pix_fmt yuv420p -crf 19 \
    -c:a aac -b:a 192k -ar 48000 -movflags +faststart ../video/brain-change-shorts.mp4
  rm -f ../video/raw.mp4
fi
