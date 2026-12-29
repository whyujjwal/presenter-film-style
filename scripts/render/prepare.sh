#!/bin/zsh
# A copy of the recording that is quick to edit, with nothing visible lost, and its sound: prepare.sh recording.mp4 film-folder
set -eu
mkdir -p $2/media
ffmpeg -nostdin -v error -y -i $1 -map 0:v:0 -map 0:a:0 -c:v h264_videotoolbox -profile:v high -b:v 70M -maxrate 110M -bufsize 140M -g 10 -bf 0 \
  -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 -c:a copy -movflags +faststart $2/media/recording.mp4
ffmpeg -nostdin -v error -y -i $1 -vn -ac 1 -ar 48000 -c:a pcm_s16le $2/voice.wav
ffprobe -v error -select_streams v:0 -show_entries stream=width,height,r_frame_rate,nb_frames -of default=nw=1 $2/media/recording.mp4
