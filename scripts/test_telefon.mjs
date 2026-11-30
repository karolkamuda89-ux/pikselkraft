// Test strony na "slabym Androidzie": emulacja w Chrome (DevTools Protocol), bez prawdziwego telefonu.
//   node scripts/test_telefon.mjs <url> [cpu=6] [siec=slow4g|4g|brak]
// Ekran 360x780 przy gestosci 3x, procesor spowolniony <cpu> razy, siec jak wolne 4G, pusta pamiec podreczna.
// Mierzy: FCP / LCP / load, ile danych sciaga strona (pierwsze 10 s i lacznie) oraz plynnosc animacji
// (czas klatki: mediana, p95, max, % klatek ponizej 30 kl./s) w spoczynku, przy starcie rakiety i przy ladowaniu.
// Uwaga: CPU da sie spowolnic, karty graficznej telefonu juz nie – wynik plynnosci jest wiec raczej optymistyczny.
import { spawn } from 'node:child_process';
import { mkdtempSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';

const [url, cpu = '6', net = 'slow4g'] = process.argv.slice(2);
const NETS = {
  slow4g: { latency: 150, downloadThroughput: 1638400 / 8, uploadThroughput: 750000 / 8 },
  '4g': { latency: 60, downloadThroughput: 9000000 / 8, uploadThroughput: 3000000 / 8 },
};
const port = 9600 + Math.floor(Math.random() * 300);
const chrome = spawn('C:/Program Files/Google/Chrome/Application/chrome.exe', [
  '--headless=new', '--enable-gpu', '--hide-scrollbars', `--remote-debugging-port=${port}`,
  `--user-data-dir=${mkdtempSync(join(tmpdir(), 'tel-'))}`, 'about:blank',
], { stdio: 'ignore' });
const sleep = ms => new Promise(r => setTimeout(r, ms));
let targets;
for (let i = 0; i < 50; i++) { try { targets = await (await fetch(`http://127.0.0.1:${port}/json`)).json(); break; } catch { await sleep(200); } }
const ws = new WebSocket(targets.find(t => t.type === 'page').webSocketDebuggerUrl);
await new Promise(r => ws.addEventListener('open', r));
let id = 0; const pending = new Map(); const events = [];
ws.addEventListener('message', e => {
  const m = JSON.parse(e.data);
  if (m.id && pending.has(m.id)) { pending.get(m.id)(m.result); pending.delete(m.id); }
  else if (m.method) events.push(m);
});
const send = (method, params = {}) => new Promise(r => { const i = ++id; pending.set(i, r); ws.send(JSON.stringify({ id: i, method, params })); });
const ev = async expr => (await send('Runtime.evaluate', { expression: expr, awaitPromise: true, returnByValue: true })).result.value;

await send('Network.enable');
await send('Network.setCacheDisabled', { cacheDisabled: true });
if (NETS[net]) await send('Network.emulateNetworkConditions', { offline: false, ...NETS[net] });
await send('Emulation.setDeviceMetricsOverride', { width: 360, height: 780, deviceScaleFactor: 3, mobile: true });
await send('Emulation.setTouchEmulationEnabled', { enabled: true, maxTouchPoints: 5 });
await send('Emulation.setUserAgentOverride', { userAgent: 'Mozilla/5.0 (Linux; Android 11; moto g(30)) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0 Mobile Safari/537.36' });
await send('Emulation.setCPUThrottlingRate', { rate: +cpu });
await send('Page.enable');
// LCP zbierany od pierwszej chwili ladowania strony
await send('Page.addScriptToEvaluateOnNewDocument', { source: `window.__lcp=0;new PerformanceObserver(l=>{for(const e of l.getEntries())window.__lcp=e.startTime}).observe({type:'largest-contentful-paint',buffered:true});` });
const t0 = Date.now();
await send('Page.navigate', { url });

// dane: suma zakonczonych pobran w czasie
const bytesUntil = ms => events.filter(e => e.method === 'Network.loadingFinished' && e._t <= ms).reduce((a, e) => a + e.params.encodedDataLength, 0);
const stamp = setInterval(() => events.forEach(e => { if (e._t === undefined) e._t = Date.now() - t0; }), 50);
await sleep(12000);
const load = await ev(`JSON.stringify((()=>{const n=performance.getEntriesByType('navigation')[0];const f=performance.getEntriesByName('first-contentful-paint')[0];return {fcp:Math.round(f?f.startTime:0),lcp:Math.round(window.__lcp),dcl:Math.round(n.domContentLoadedEventEnd),load:Math.round(n.loadEventEnd)}})())`);

const frames = `(async (ms) => { const t=[]; let l=performance.now(); const t0=l; while(performance.now()-t0<ms){ await new Promise(r=>requestAnimationFrame(r)); const n=performance.now(); t.push(n-l); l=n; } t.sort((a,b)=>a-b); const q=p=>+t[Math.min(t.length-1,Math.floor(t.length*p))].toFixed(1); return {fps:Math.round(t.length/(ms/1000)), med:q(.5), p95:q(.95), max:q(1), wolne:Math.round(100*t.filter(x=>x>34).length/t.length)+'%'}; })`;
const swipe = `(()=>{const s=document.querySelector('.story'); const mk=(type,y)=>new TouchEvent(type,{bubbles:true,cancelable:true,touches:type==='touchend'?[]:[new Touch({identifier:1,target:s,clientX:180,clientY:y})],changedTouches:[new Touch({identifier:1,target:s,clientX:180,clientY:y})]}); s.dispatchEvent(mk('touchstart',500)); s.dispatchEvent(mk('touchend',420)); return 1;})()`;
const idle = JSON.parse(JSON.stringify(await ev(`${frames}(3000)`)));
await ev(swipe);
const launch = await ev(`${frames}(3000)`);
const landing = await ev(`${frames}(3500)`);
clearInterval(stamp);
const kb = b => Math.round(b / 1024);
console.log(JSON.stringify({
  ustawienia: { cpu: cpu + 'x', siec: net },
  ladowanie_ms: JSON.parse(load),
  dane_kb: { do_3s: kb(bytesUntil(3000)), do_10s: kb(bytesUntil(10000)), lacznie: kb(bytesUntil(1e9)) },
  plynnosc: { spoczynek: idle, start_rakiety: launch, ladowanie_sceny_2: landing },
}, null, 1));
ws.close(); chrome.kill(); process.exit(0);
