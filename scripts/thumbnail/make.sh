#!/bin/zsh
# One 1920x1080 thumbnail, as number 1 of the film: background, person with a glow, two lines of words.
# make.sh PLATE.png FILM.mp4 SECONDS "small line" "big line" OUT.jpg [glow colour] [big line colour]
set -eu
here=${0:A:h}; root=$here/../..; plate=${1:A}; film=${2:A}; at=$3; small=$4; big=$5; out=${6:A}; glow=${7:-#ffc02a}; ink=${8:-FFD21F}
w=$(mktemp -d); trap 'rm -rf $w' EXIT
[ -x $here/cut ] || swiftc -O $here/cut.swift -o $here/cut
[ -x $here/text ] || swiftc -O $here/text.swift -o $here/text
ffmpeg -nostdin -v error -y -ss $at -i $film -frames:v 1 $w/person.png
$here/cut $w/person.png
magick $w/person-cut.png -trim +repage -resize x1190 \( +clone -background $glow -shadow 60x34+0+0 \) +swap -background none -layers merge +repage $w/p.png
(cd $root/fonts; mkdir -p $w/f; cp hindi.woff2 $w/f/hi.woff2; cp latin.woff2 $w/f/la.woff2)
(cd $w; $here/text a.png $small 150 FFFFFF; $here/text b.png $big 270 $ink) > /dev/null
magick -size 1920x500 gradient:'#00000000'-'#000000f0' $w/shade.png
magick $plate -resize 1920x1080^ -gravity center -extent 1920x1080 -gravity northwest \
  $w/p.png -geometry -330-50 -composite $w/shade.png -geometry +0+580 -composite \
  \( $w/a.png -resize '1100x190>' \) -geometry +24+592 -composite \( $w/b.png -resize '1250x320>' \) -geometry +16+752 -composite \
  -strip -quality 92 -sampling-factor 4:4:4 $out
magick identify -format "%f %wx%h %B bytes\n" $out
