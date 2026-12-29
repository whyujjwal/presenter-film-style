#!/bin/zsh
# The edit plan and the words become a timeline: timeline.sh about.json plan.json timeline.json
# COMET is the folder of the comet-edits repo.
set -eu
comet=${${COMET:-$HOME/Developer/comet-edits}:A}; a=${1:A}; p=${2:A}; o=${3:A}; b=${0:A:h}/.build; mkdir -p $b/src
[ -d $comet/crates/core ] || { echo "Set COMET to the comet-edits folder."; exit 1; }
cat > $b/Cargo.toml <<T
[package]
name="plan-to-timeline"
version="0.1.0"
edition="2024"
[workspace]
[dependencies]
superedit-core={path="$comet/crates/core"}
serde_json="1"
T
cat > $b/src/main.rs <<'T'
use superedit_core::talk::*;
fn main() {
    let a: Vec<String> = std::env::args().collect();
    let read = |p: &str| std::fs::read_to_string(p).expect(p);
    let about: About = serde_json::from_str(&read(&a[1])).expect("the words cannot be read");
    let plan: Plan = serde_json::from_str(&read(&a[2])).expect("the plan cannot be read");
    let t = build("film", &plan, std::slice::from_ref(&about), None);
    std::fs::write(&a[3], serde_json::to_string(&t).unwrap()).unwrap();
}
T
cargo run -q --manifest-path $b/Cargo.toml -- $a $p $o && echo "wrote $o"
