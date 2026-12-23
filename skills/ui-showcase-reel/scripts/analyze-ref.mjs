// Contact sheets + cut list of a reference reel.
// usage: node analyze-ref.mjs <video.mp4> <outDir>   (run inside a folder with ffmpeg-static installed)
import { execFileSync } from "node:child_process";
import { createRequire } from "node:module";
import fs from "node:fs";
import path from "node:path";

const require = createRequire(path.join(process.cwd(), "package.json"));
const ffmpeg = require("ffmpeg-static");
const [, , video, outDir = "ref"] = process.argv;
if (!video) { console.error("usage: node analyze-ref.mjs <video> <outDir>"); process.exit(1); }
fs.mkdirSync(outDir, { recursive: true });
const base = path.basename(video, path.extname(video)).replace(/\W+/g, "-");

execFileSync(ffmpeg, ["-v", "error", "-y", "-i", video, "-vf", "fps=3,scale=240:-1,tile=9x3",
  path.join(outDir, `${base}-sheet-%d.png`)]);

let log = "";
try {
  execFileSync(ffmpeg, ["-hide_banner", "-i", video, "-vf", "select='gt(scene,0.25)',showinfo", "-f", "null", "-"],
    { stdio: ["ignore", "ignore", "pipe"] });
} catch (e) { log = String(e.stderr || ""); }
// ffmpeg writes showinfo to stderr even on success
if (!log) log = String(execFileSync(ffmpeg, ["-hide_banner", "-i", video, "-vf", "select='gt(scene,0.25)',showinfo", "-f", "null", "-"],
  { encoding: "utf8", stdio: ["ignore", "pipe", "pipe"] }) || "");
const cuts = [...log.matchAll(/pts_time:([\d.]+)/g)].map(m => +(+m[1]).toFixed(2));
const gaps = cuts.slice(1).map((c, i) => +(c - cuts[i]).toFixed(2));
const report = { video, cuts, count: cuts.length, meanShot: gaps.length ? +(gaps.reduce((a, b) => a + b, 0) / gaps.length).toFixed(2) : null };
fs.writeFileSync(path.join(outDir, `${base}-cuts.json`), JSON.stringify(report, null, 2));
console.log(report);
