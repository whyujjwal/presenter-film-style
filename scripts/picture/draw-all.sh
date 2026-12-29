#!/bin/zsh
# Draws every line "name|what to draw" of a list, six at a time: draw-all.sh pictures/objects.txt [folder]
here=${0:A:h}; to=${2:-drawn}
grep -v '^#' $1 | grep '|' | tr '\n' '\0' | xargs -0 -P 6 -I{} zsh -c 'l=$1; "$2/draw.sh" "${l%%|*}" "${l#*|}" "$3"' _ {} $here $to
