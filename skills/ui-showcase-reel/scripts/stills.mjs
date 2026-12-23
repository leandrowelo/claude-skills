// Quick QA: render chosen timestamps of stage.html into one contact sheet (ref/stills.png).
// usage: node stills.mjs 0.2 0.7 2.4 ...
import puppeteer from "puppeteer-core";
import path from "node:path";
import { pathToFileURL } from "node:url";

const times = process.argv.slice(2).map(Number);
const browser = await puppeteer.launch({
  executablePath: "C:/Program Files/Google/Chrome/Application/chrome.exe", headless: "new",
  args: ["--allow-file-access-from-files", "--disable-web-security", "--hide-scrollbars", "--force-color-profile=srgb"],
});
const page = await browser.newPage();
await page.setViewport({ width: 540, height: 960, deviceScaleFactor: 1 });
page.on("console", m => console.log("page:", m.type(), m.text()));
page.on("pageerror", e => console.log("pageerror:", e.message));
await page.goto(pathToFileURL(path.resolve("stage.html")).href, { waitUntil: "networkidle0", timeout: 120000 });
await page.evaluate(() => window.ready);
const shots = [];
for (const t of times) {
  await page.evaluate(t => window.renderAt(t), t);
  await page.evaluate(() => new Promise(r => requestAnimationFrame(() => requestAnimationFrame(r))));
  shots.push(await page.screenshot({ encoding: "base64", type: "jpeg", quality: 80 }));
}
// compose sheet in the page itself
const cols = Math.min(times.length, 6), w = 270, h = 480;
await page.setContent(`<body style="margin:0;background:#888">${shots.map((s, i) =>
  `<div style="position:absolute;left:${(i % cols) * w}px;top:${Math.floor(i / cols) * (h + 24)}px;width:${w}px;font:14px sans-serif;color:#fff">
   <img src="data:image/jpeg;base64,${s}" style="width:${w}px;height:${h}px;display:block">${times[i]}s</div>`).join("")}</body>`);
await page.setViewport({ width: cols * w, height: Math.ceil(times.length / cols) * (h + 24), deviceScaleFactor: 1 });
await page.screenshot({ path: "ref/stills.png" });
await browser.close();
console.log("ok", times.length);
