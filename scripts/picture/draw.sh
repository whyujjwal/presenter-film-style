#!/bin/zsh
# Draws one engraved object with Codex: draw.sh NAME "what to draw" [folder]
# Needs Codex, signed in with a ChatGPT plan. No API key.
set -u
here=${0:A:h}/../..; name=$1; what=$2; to=${3:-drawn}/$name
codex=${CODEX:-$(command -v codex || echo /Applications/ChatGPT.app/Contents/Resources/codex-cli/bin/codex)}
mkdir -p $to; cp $here/pictures/reference/bell.png $to/ref1.png; cp $here/pictures/reference/shed.png $to/ref2.png; cd $to
prompt=$(<$here/pictures/prompt-engraving.txt)
timeout 560 $codex exec --skip-git-repo-check --sandbox workspace-write -i ref1.png -i ref2.png -- "${prompt//\{WHAT\}/$what}" </dev/null > log.txt 2>&1
rm -f ref1.png ref2.png
[ -f out.png ] && echo "$name ok" || { echo "$name failed"; tail -3 log.txt | cut -c1-300; exit 1; }
