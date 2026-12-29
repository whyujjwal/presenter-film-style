#!/bin/zsh
# Draws the film: render.sh film.json media-folder out.mp4 [draft]
# 4K at a quality where nothing visible is lost. With "draft" it is 1080p and much quicker.
# Parts that are already drawn are kept in .drawn, so a stopped render goes on where it was.
# PAGES and WORKERS need patches/share-render.patch in comet-edits. Without it, leave WORKERS at 1.
set -eu
comet=${${COMET:-$HOME/Developer/comet-edits}:A}; film=${1:A}; media=${2:A}; out=${3:A}; kind=${4:-full}; n=${WORKERS:-1}
export RENDER_FINE=1; [ $kind = draft ] && unset RENDER_FINE || export RENDER_SCALE=2
export PAGES=${PAGES:-3}; drawn=${out:h}/.drawn-$kind; mkdir -p $drawn
(cd $comet; cargo build -q --release -p superedit-export)
go=$comet/target/release/superedit-export
if [ $n -gt 1 ]; then
  grep -q '"SHARE"' $comet/crates/export/src/lib.rs || { echo "Apply patches/share-render.patch in comet-edits first, or leave WORKERS out."; exit 1; }
  for ((k=0; k<n; k++)); do SHARE=$k/$n $go $film $media/files.json $drawn $drawn/part$k.mp4 > $drawn/log$k.txt 2>&1 & done; wait
  # Each worker leaves the others' parts undrawn, so it ends without a film. The run below joins them all.
fi
$go $film $media/files.json $drawn $out
ls -la $out
