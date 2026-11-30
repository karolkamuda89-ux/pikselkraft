// Zrzut strony przez Chrome DevTools Protocol.
// node scripts/zrzut.mjs <url> <plik.png> <szer> <wys> <skala> [scrollY] [mobile] [full]
// Odrzuca baner cookies, przewija strone (leniwe obrazki, animacje wejscia), "full" = cala strona.
// Wymaga Chrome i Node 22+ (wbudowany WebSocket). Dalej: scripts/potnij_zrzut.py
import { spawn } from 'node:child_process';
import { writeFileSync, mkdtempSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';

const [url, out, w, h, scale, scrollY = '0', mobile = '', full = ''] = process.argv.slice(2);
const port = 9333 + Math.floor(Math.random() * 500);
const chrome = spawn('C:/Program Files/Google/Chrome/Application/chrome.exe', [
  '--headless=new', '--disable-gpu', '--hide-scrollbars', `--remote-debugging-port=${port}`,
  `--user-data-dir=${mkdtempSync(join(tmpdir(), 'shot-'))}`, 'about:blank',
], { stdio: 'ignore' });
const sleep = ms => new Promise(r => setTimeout(r, ms));

let targets;
for (let i = 0; i < 50; i++) {
  try { targets = await (await fetch(`http://127.0.0.1:${port}/json`)).json(); break; } catch { await sleep(200); }
}
const page = targets.find(t => t.type === 'page');
const ws = new WebSocket(page.webSocketDebuggerUrl);
await new Promise(r => ws.addEventListener('open', r));
let id = 0; const pending = new Map();
ws.addEventListener('message', e => {
  const m = JSON.parse(e.data);
  if (m.id && pending.has(m.id)) { pending.get(m.id)(m.result); pending.delete(m.id); }
});
const send = (method, params = {}) => new Promise(r => { const i = ++id; pending.set(i, r); ws.send(JSON.stringify({ id: i, method, params })); });
const evalJs = expr => send('Runtime.evaluate', { expression: expr, awaitPromise: true, returnByValue: true });

await send('Emulation.setDeviceMetricsOverride', { width: +w, height: +h, deviceScaleFactor: +scale, mobile: !!mobile });
if (mobile) await send('Emulation.setUserAgentOverride', { userAgent: 'Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1' });
await send('Page.enable');
await send('Page.navigate', { url });
await sleep(5000);
// odrzuc baner cookies (najbardziej prywatna opcja), jesli jest
// baner tylko informacyjny (same niezbedne cookies, jeden przycisk "Akceptuję") – zamykamy go, zeby nie zaslanial zrzutu
await evalJs(`(() => { const all = [...document.querySelectorAll('button,a')];
  const no = all.find(b => /^\\s*Odrzuć\\s*$/i.test(b.textContent));
  (no || all.find(b => /^\\s*Akceptuję\\s*$/i.test(b.textContent)))?.click(); })()`);
// przewin cala strone, zeby zaladowaly sie leniwe obrazki, potem wroc na zadana pozycje
await evalJs(`(async()=>{for(let y=0;y<document.body.scrollHeight;y+=400){scrollTo(0,y);await new Promise(r=>setTimeout(r,120));}scrollTo(0,${+scrollY});})()`);
await sleep(2500);
let shotParams = { format: 'png' };
if (full) {
  // pelna strona bez zmiany wysokosci okna (inaczej sekcje 100vh rozciagaja sie na cala strone)
  const { result } = await evalJs('Math.ceil(document.documentElement.scrollHeight)');
  await evalJs('scrollTo(0,0)');
  await sleep(1500);
  shotParams = { format: 'png', captureBeyondViewport: true, clip: { x: 0, y: 0, width: +w, height: result.value, scale: 1 } };
}
const { data } = await send('Page.captureScreenshot', shotParams);
writeFileSync(out, Buffer.from(data, 'base64'));
console.log('zapisano', out);
ws.close(); chrome.kill();
process.exit(0);
