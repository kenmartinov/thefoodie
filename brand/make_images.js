// Makes the pictures people see outside the site:
//   site/share-<lang>.jpg      preview card for shared links (1200x630)
//   site/apple-touch-icon.png  icon on a phone home screen (iPhone)
//   site/icon-192.png, icon-512.png, icon-512-round.png  the same icon for Android and computers (app.webmanifest)
//   site/favicon.ico           browser tab logo for older browsers
// The tab logo itself is site/favicon.svg. The headline comes from "h1" in i18n_ui.py.
// Only needed after changing the logo, the headline or the photo. Run from the repo root,
// with Playwright installed: node brand/make_images.js
const { chromium } = require('playwright');
const { execFileSync } = require('child_process');
const fs = require('fs'), path = require('path');
const site = path.join(__dirname, '..', 'site');
// CC0 photo (no credit needed on the card): keep it that way when swapping it.
const PHOTO = 'img/kip-met-sperziebonen-en-krieltjes.jpg';
const T = JSON.parse(execFileSync('python3', ['-c',
  'import json;from i18n_ui import UI,LANGS;print(json.dumps({l:[UI["h1"][l]] for l in LANGS}))'],
  { cwd: path.join(__dirname, '..') }));
const uri = (f, type) => `data:${type};base64,` + fs.readFileSync(path.join(site, f)).toString('base64');
const font = (name, f) => `@font-face{font-family:${name};font-weight:100 900;src:url(${uri('fonts/' + f, 'font/woff2')})}`;
const esc = s => s.replace(/&/g, '&amp;').replace(/</g, '&lt;');

const card = (lang, [h1]) => `<!DOCTYPE html><html lang="${lang}"><meta charset="utf-8"><style>
@font-face{font-family:Hand;font-style:italic;font-weight:100 900;src:url(${uri('fonts/fraunces-it-latin.woff2', 'font/woff2')})}${font('Fraunces', 'fraunces.woff2')}${font('Fraunces2', 'fraunces-ext.woff2')}${font('Atkinson', 'atkinson-700.woff2')}
*{box-sizing:border-box;margin:0}
body{width:1200px;height:630px;background:#F7F3EA;color:#2B2A26;position:relative;overflow:hidden}
.t{position:absolute;left:64px;top:0;bottom:0;width:570px;display:flex;flex-direction:column;justify-content:center}
.logo{font:italic 700 66px/1 Hand;color:#2F5D3A}.logo span{color:#D9A441}
h1{font:600 60px/1.1 Fraunces,Fraunces2;letter-spacing:-.01em;margin:30px 0 28px;text-wrap:balance}
p{font:700 24px/1.4 Atkinson;color:#2F5D3A}
.arch{position:absolute;right:0;top:0;bottom:0;width:530px;background:#E9DEC9;border-radius:265px 0 0 265px}
.plate{position:absolute;right:36px;top:75px;width:480px;height:480px;border-radius:50%;
 background:url(${uri(PHOTO, 'image/jpeg')}) center/602px;box-shadow:0 14px 34px rgba(60,45,20,.22)}
</style><div class="arch"></div><div class="plate"></div>
<div class="t"><div class="logo">thefoodie<span>.nl</span></div><h1>${esc(h1)}</h1><p>Albert Heijn · Jumbo · Aldi<br>Vomar · Spar · DekaMarkt</p></div>`;

(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1200, height: 630 } });
  for (const lang in T) {
    await p.setContent(card(lang, T[lang]));
    await p.evaluate(() => document.fonts.ready);
    await p.screenshot({ path: path.join(site, `share-${lang}.jpg`), type: 'jpeg', quality: 88 });
  }
  const svg = fs.readFileSync(path.join(site, 'favicon.svg'), 'utf8');
  const png = async (size, square) => {
    await p.setViewportSize({ width: size, height: size });
    await p.setContent(`<style>*{margin:0}svg{display:block;width:${size}px;height:${size}px}</style>` +
      (square ? svg.replace('rx="14"', 'rx="0"') : svg)); // phones round the corners themselves
    return p.screenshot({ omitBackground: !square });
  };
  fs.writeFileSync(path.join(site, 'apple-touch-icon.png'), await png(180, true));
  // Android may cut the icon into a circle: same background, the letter smaller so nothing falls off
  await p.setViewportSize({ width: 512, height: 512 });
  await p.setContent(`<style>*{margin:0}body{background:#2F5D3A}svg{display:block;width:512px;height:512px;transform:scale(.74)}</style>${svg}`);
  fs.writeFileSync(path.join(site, 'icon-512-round.png'), await p.screenshot());
  for (const s of [192, 512]) fs.writeFileSync(path.join(site, `icon-${s}.png`), await png(s, true));
  // .ico = small header + one PNG per size
  const sizes = [16, 32, 48], imgs = [];
  for (const s of sizes) imgs.push(await png(s, false));
  const head = Buffer.alloc(6 + 16 * sizes.length);
  head.writeUInt16LE(1, 2); head.writeUInt16LE(sizes.length, 4);
  let at = head.length;
  sizes.forEach((s, i) => {
    const o = 6 + 16 * i;
    head[o] = head[o + 1] = s;
    head.writeUInt16LE(1, o + 4); head.writeUInt16LE(32, o + 6);
    head.writeUInt32LE(imgs[i].length, o + 8); head.writeUInt32LE(at, o + 12);
    at += imgs[i].length;
  });
  fs.writeFileSync(path.join(site, 'favicon.ico'), Buffer.concat([head, ...imgs]));
  await b.close();
})();
