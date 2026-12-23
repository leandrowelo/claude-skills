#!/bin/bash
# contact-sheet.sh <clip.mp4> [outdir]
# Writes <outdir>/sheet.jpg (one frame per second, 6 columns) and prints per-second
# luminance (YAVG 0-255), saturation (SATAVG 0-255) and motion (mean abs frame
# difference between consecutive frames at 12 fps, averaged per second, 0-255). Compare with the QA thresholds in SKILL.md.
# Needs ffmpeg: set FFMPEG to the binary, or have ffmpeg on PATH.
set -e
FF="${FFMPEG:-ffmpeg}"
IN="$1"; OUT="${2:-.}"; mkdir -p "$OUT"
DUR=$("$FF" -i "$IN" 2>&1 | grep Duration | sed 's/.*Duration: \([0-9:.]*\),.*/\1/' | awk -F: '{print $1*3600+$2*60+$3}')
COLS=6; ROWS=$(node -e "console.log(Math.max(1, Math.ceil(Math.ceil($DUR)/$COLS)))")
"$FF" -hide_banner -loglevel error -y -i "$IN" -vf "fps=1,scale=384:216,tile=${COLS}x${ROWS}" -frames:v 1 -q:v 3 "$OUT/sheet.jpg"
echo "sheet: $OUT/sheet.jpg  (duration ${DUR}s)"
echo "sec  YAVG  SAT   motion"
"$FF" -hide_banner -loglevel error -i "$IN" -vf "fps=1,signalstats,metadata=print:file=-" -f null - 2>/dev/null > "$OUT/.stats.txt"
"$FF" -hide_banner -loglevel error -i "$IN" -vf "fps=12,tblend=all_mode=difference,signalstats,metadata=print:file=-" -f null - 2>/dev/null > "$OUT/.motion.txt"
node -e "
const fs=require('fs');
const parse=(f,keys)=>{let i=-1,rows=[];fs.readFileSync(f,'utf8').split('\n').forEach(l=>{const m=l.match(/^frame:(\d+)/);if(m){i=+m[1];rows[i]={};}for(const k of keys){const r=l.match(new RegExp('lavfi\\\\.signalstats\\\\.'+k+'=([0-9.]+)'));if(r&&rows[i])rows[i][k]=+r[1];}});return rows;};
const s=parse('$OUT/.stats.txt',['YAVG','SATAVG']);const m12=parse('$OUT/.motion.txt',['YAVG']);const m=[];for(let i=0;i<m12.length;i++){const sec=Math.floor(i/12);if(!m[sec])m[sec]={n:0,sum:0};if(m12[i]&&m12[i].YAVG!==undefined&&i%12!==0){m[sec].n++;m[sec].sum+=m12[i].YAVG;}}for(const k in m)m[k]={YAVG:m[k].n?m[k].sum/m[k].n:0};
s.forEach((r,i)=>console.log(String(i).padStart(3),' ',String(Math.round(r.YAVG||0)).padStart(4),' ',String(Math.round(r.SATAVG||0)).padStart(3),' ',m[i]?(m[i].YAVG).toFixed(1):'-'));
const ys=s.map(r=>r.YAVG||0);let jumps=0;for(let i=1;i<ys.length;i++)if(Math.abs(ys[i]-ys[i-1])>40)jumps++;
console.log('luminance jumps >40 between adjacent seconds:',jumps,' | saturation max:',Math.round(Math.max(...s.map(r=>r.SATAVG||0))));
"
rm -f "$OUT/.stats.txt" "$OUT/.motion.txt"
