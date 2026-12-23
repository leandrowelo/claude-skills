// Deterministic frame renderer for an HTML motion stage.
// The page must expose window.ready (Promise) and window.renderAt(seconds).
// usage: node render.mjs stage.html frames/ --fps 30 --dur 15 [--from 0] [--to 450] [--chrome path]
import { createRequire } from "node:module";
import path from "node:path";
import fs from "node:fs";
import { pathToFileURL } from "node:url";

const require = createRequire(path.join(process.cwd(), "package.json"));
const puppeteer = require("puppeteer-core");
const args = process.argv.slice(2);
const opt = (k, d) => { const i = args.indexOf(`--${k}`); return i >= 0 ? args[i + 1] : d; };
const [html, outDir = "frames"] = args.filter(a => !a.startsWith("--") && !args[args.indexOf(a) - 1]?.startsWith("--"));
const fps = +opt("fps", 30), dur = +opt("dur", 15);
const total = Math.round(fps * dur);
const from = +opt("from", 0), to = +opt("to", total);
const chrome = opt("chrome", "C:/Program Files/Google/Chrome/Application/chrome.exe");

fs.mkdirSync(outDir, { recursive: true });
const browser = await puppeteer.launch({
  executablePath: chrome, headless: "new",
  args: ["--allow-file-access-from-files", "--disable-web-security", "--hide-scrollbars", "--force-color-profile=srgb"],
});
const page = await browser.newPage();
await page.setViewport({ width: 540, height: 960, deviceScaleFactor: 2 });
page.on("console", m => { if (m.type() === "error") console.log("page:", m.text()); });
await page.goto(pathToFileURL(path.resolve(html)).href, { waitUntil: "networkidle0", timeout: 120000 });
await page.evaluate(() => window.ready);
const t0 = Date.now();
for (let i = from; i < to; i++) {
  await page.evaluate(t => window.renderAt(t), i / fps);
  await page.evaluate(() => new Promise(r => requestAnimationFrame(() => requestAnimationFrame(r))));
  await page.screenshot({ path: path.join(outDir, String(i + 1).padStart(5, "0") + ".jpg"), type: "jpeg", quality: 92 });
  if (i % 30 === 0) console.log(`frame ${i + 1}/${total}  ${((Date.now() - t0) / 1000).toFixed(0)}s`);
}
await browser.close();
console.log(`done ${to - from} frames in ${((Date.now() - t0) / 1000).toFixed(0)}s`);
