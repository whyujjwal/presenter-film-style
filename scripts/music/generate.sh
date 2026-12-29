#!/bin/zsh
# The four pieces of the score, about two minutes each: generate.sh [folder]
# Uses ACE-Step 1.5 on this Mac through media-studio. The same words and seeds work in any ACE-Step.
ms=${MS:-$HOME/Developer/media-studio/bin/ms}; to=${1:-music}; mkdir -p $to
all="80 bpm, D major, instrumental background score for a teacher explaining, steady even volume from start to end, soft and unobtrusive, no drums hits, no risers, no drops, no vocals, clean warm studio recording"
g(){ $ms music gen --prompt "$2, $all" --dur 120 --bpm 80 --seed $3 --out $to/$1.wav 2>&1 | tail -2; }
g s1 "gentle felt piano arpeggios with a soft warm string pad and light plucked acoustic guitar, curious and hopeful documentary" 11
g s2 "soft pizzicato strings and marimba over a warm cello drone, light fingertip percussion, thoughtful business documentary" 22
g s3 "warm santoor and felt piano over soft tanpura drone and gentle strings, light tabla, Indian documentary, homely and sincere" 33
g s4 "slow hopeful piano and warm swelling strings with soft acoustic guitar, sincere uplifting documentary ending" 44
