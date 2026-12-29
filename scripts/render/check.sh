#!/bin/zsh
# Looks at the finished film: check.sh film.mp4 voice.wav [sheet.jpg]
# Size and speed, loudness (aim for -14 LUFS, peaks under -1), whether the voice still fits the picture, and 30 frames on one sheet.
set -eu
f=$1; sheet=${3:-${f:r}-sheet.jpg}; w=$(mktemp -d); trap 'rm -rf $w' EXIT
ffprobe -v error -select_streams v:0 -show_entries stream=width,height,r_frame_rate,nb_frames,bit_rate:format=duration,size -of default=nw=1 $f
ffmpeg -nostdin -hide_banner -i $f -map 0:a -af ebur128=peak=true -f null - 2>&1 | grep -E "^ +(I|LRA|Peak):" > $w/loud &
len=$(ffprobe -v error -show_entries format=duration -of csv=p=0 $f)
for i in {0..29}; do ffmpeg -nostdin -v error -y -ss $((len * (i + .5) / 30)) -i $f -frames:v 1 -vf scale=480:-2 $w/$(printf %02d $i).jpg & (( i % 6 == 5 )) && wait; done; wait
cat $w/loud
magick montage $w/*.jpg -tile 5x -geometry +4+4 $sheet; echo "frames: $sheet"
${PYTHON:-python3} ${0:A:h}/sync.py $f $2
