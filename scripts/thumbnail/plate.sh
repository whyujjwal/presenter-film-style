#!/bin/zsh
# Draws one thumbnail background with Codex: plate.sh NAME "what to draw" [folder]
set -u
here=${0:A:h}/../..; to=${3:-plates}/$1; mkdir -p $to; cd $to
codex=${CODEX:-$(command -v codex || echo /Applications/ChatGPT.app/Contents/Resources/codex-cli/bin/codex)}
prompt=$(<$here/pictures/prompt-thumbnail.txt)
timeout 560 $codex exec --skip-git-repo-check --sandbox workspace-write -- "${prompt//\{WHAT\}/$2}" </dev/null > log.txt 2>&1
[ -f out.png ] && echo "$1 ok" || { echo "$1 failed"; tail -3 log.txt | cut -c1-300; exit 1; }
