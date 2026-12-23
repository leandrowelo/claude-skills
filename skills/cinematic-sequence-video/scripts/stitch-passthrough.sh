#!/bin/bash
# stitch-passthrough.sh <out.mp4> <transition> <seconds> <clipA> <clipB> [clipC ...]
# Joins clips in order with the same xfade transition and prints the cut fractions
# for the page (data-seq-cuts) and the join length (data-seq-mix).
# transition: fadewhite (haze / light pass-through), fadeblack (designed black-out),
#             wipeup / slideup (through an opening), fade (last resort: reads as an edit)
# Use 0.6-1.0 s joins. Needs ffmpeg (FFMPEG env or on PATH) and node.
set -e
FF="${FFMPEG:-ffmpeg}"
OUT="$1"; TR="$2"; D="$3"; shift 3
CLIPS=("$@"); N=${#CLIPS[@]}
dur(){ "$FF" -i "$1" 2>&1 | grep Duration | sed 's/.*Duration: \([0-9:.]*\),.*/\1/' | awk -F: '{print $1*3600+$2*60+$3}'; }
INPUTS=""; FILTER=""; DURS=()
for i in "${!CLIPS[@]}"; do INPUTS="$INPUTS -i \"${CLIPS[$i]}\""; DURS+=("$(dur "${CLIPS[$i]}")"); FILTER="$FILTER[$i:v]setpts=PTS-STARTPTS,fps=24,format=yuv420p[c$i];"; done
PREV="c0"; OFF=0; CUTS=()
for ((i=1;i<N;i++)); do
  OFF=$(node -e "console.log(($OFF + ${DURS[$((i-1))]} - $D).toFixed(3))")
  CUTS+=("$OFF")
  LBL="x$i"; [ $i -eq $((N-1)) ] && LBL="v"
  FILTER="$FILTER[$PREV][c$i]xfade=transition=$TR:duration=$D:offset=$OFF[$LBL];"
  PREV="$LBL"
done
eval "\"$FF\" -hide_banner -loglevel error -y $INPUTS -filter_complex \"${FILTER%;}\" -map \"[v]\" -c:v libx264 -preset slow -crf 16 -pix_fmt yuv420p \"$OUT\""
T=$(dur "$OUT")
echo "output $OUT  total ${T}s"
node -e "const T=$T,D=$D;const cuts=[$(IFS=,; echo "${CUTS[*]}")].map(c=>((c+D)/T).toFixed(4));console.log('data-seq-cuts=\"'+cuts.join(',')+'\" data-seq-mix=\"'+(D/T).toFixed(4)+'\"');"
