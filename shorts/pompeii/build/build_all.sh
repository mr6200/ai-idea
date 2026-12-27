#!/usr/bin/env bash
# Rebuild the pompeii Short end to end:
# SVG overlays -> VectorCraft PNG layers -> footage fitted to scenes -> subtitles/audio -> EffectCraft project -> MP4.
# WAN clips and Seedream stills are committed in footage/; to make them again see gen_footage.py (README, costs money).
set -euo pipefail
cd "$(dirname "$0")"

# fonts (shorts/fonts, OFL)
mkdir -p ~/.fonts && cp ../../fonts/*.ttf ~/.fonts/ && fc-cache -f
python3 gen_scenes.py
mkdir -p ../scenes
conv() {
  f="$1"; id=$(basename "$(dirname "$f")"); n=$(basename "$f" .svg)
  if [ "$n" = "_full" ]; then
    vectorcraft-cli convert "$f" "../scenes/$id.vectorcraft" >/dev/null
    vectorcraft-cli convert "$f" "../scenes/$id.png" >/dev/null
  else
    mkdir -p "parts/$id"; vectorcraft-cli convert "$f" "parts/$id/$n.png" >/dev/null
  fi
}
export -f conv
printf '%s\n' svg/S*/*.svg | xargs -P 4 -I{} bash -c 'conv {}'   # 4 at a time
if [ "${1:-}" = "--overlays" ]; then exit; fi
python3 prep_footage.py    # WAN clips slowed/graded to scene length -> parts/Sxx/video.mp4, scene previews
python3 timeline.py
python3 gen_storyboard.py  # storyboard.html/.png from the scene art
python3 gen_thumbnail.py
python3 gen_subtitles.py
python3 gen_narration.py   # Google Cloud TTS (GOOGLE_TTS_API_KEY); cached in tts/
# preview copy of the narration for review (narration.wav itself is regenerated, not committed)
mkdir -p ../audio
ffmpeg -v error -y -i narration.wav -c:a libmp3lame -b:a 128k ../audio/narration-preview.mp3
python3 gen_audio.py
python3 gen_effectcraft.py

mkdir -p ../video
effectcraft-cli script build.jsx --empty --save-as ../video/pompeii.ecproj
INTRO=1.5   # (user request, 2026-11-05) seconds of thumbnail before the video (subtitle and chapter times shift by this)
if [ "${1:-}" = "--render" ]; then
  effectcraft-cli render --project ../video/pompeii.ecproj --comp Main \
    --out ../video/raw.mp4 --format h264 --audio on --quality best
  # the thumbnail as a 1.5 s silent opening card (user request), then the render;
  # loudness-normalised audio (single-pass loudnorm lands near -16, so +1.8 dB under a limiter), H.264 Main profile, moov atom up front for previews
  ffmpeg -v error -y -i ../video/raw.mp4 \
    -loop 1 -framerate 30 -t "$INTRO" -i ../thumbnail/thumbnail.png \
    -f lavfi -t "$INTRO" -i anullsrc=r=48000:cl=stereo \
    -filter_complex "[1:v]scale=1080:1920,setsar=1,fps=30,format=yuv420p[iv];[0:v]setsar=1,fps=30,format=yuv420p[mv];\
[0:a]aformat=sample_rates=48000:channel_layouts=stereo[ma];[iv][2:a][mv][ma]concat=n=2:v=1:a=1[v][a0];\
[a0]loudnorm=I=-14:TP=-1.5:LRA=11,volume=1.8dB,alimiter=limit=0.84:level=false[a]" \
    -map "[v]" -map "[a]" -c:v libx264 -profile:v main -level 4.1 -pix_fmt yuv420p -crf 19 \
    -c:a aac -b:a 192k -ar 48000 -movflags +faststart ../video/pompeii-shorts.mp4
  rm -f ../video/raw.mp4
fi
