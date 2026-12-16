/* =========================================================================
   Historia "Rakieta" – sceny odpalane jednym ruchem.
   Dane: core/scenes.json -> szablon core/_story.html. Ten plik:
     1. uklada warstwy (pozycja, rozmiar, obrot; osobne wartosci dla telefonu) i dorysowuje gwiazdy,
     2. nawigacja: jeden ruch kolkiem / palcem / strzalka (albo klik w podpowiedz) odpala animacje
        wyjscia sceny, ktora leci sama w swoim tempie, a potem wjezdza nastepna scena; po ostatniej
        strona plynnie przewija sie do oferty; powrot na gore przywraca scene do stanu wyjsciowego,
     3. w kazdej scenie: spokojny "oddech" kamery (powolny najazd i powrot) w petli,
     4. scenariusze scen: wejscie (data-intro), np. "land" – rakieta laduje z gory, wzbija pyl;
        wyjscie (data-outro), np. "launch": drzenie rakiety, zaplon, dym na boki,
        wstrzas ekranu i odlot rakiety w gore (ok. 3,5 s),
     5. tryb edycji (/?edycja=1, tylko lokalnie): przeciaganie warstw, kolko = rozmiar,
        Shift + kolko = obrot, panel z polami i zapis do core/scenes.json.
   Bez GSAP albo przy "ograniczonym ruchu" scena stoi nieruchomo (bez petli i wstrzasow).
   ========================================================================= */
(() => {
  const story = document.querySelector('[data-story]');
  if (!story) return;
  const stage = story.querySelector('.story-stage');
  const scenes = [...story.querySelectorAll('.scene')];
  const gsap = window.gsap;
  const reduceMotion = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const edit = story.hasAttribute('data-edit');
  const STATIC = story.dataset.staticUrl || '/static/';
  if (!scenes.length) return;

  // ---------- 1. ukladanie warstw ----------
  // uklad pionowy (telefon albo ekran w pionie, np. tablet) – ten sam warunek co w CSS
  const portrait = matchMedia('(max-width: 719px), (max-aspect-ratio: 4/5)');
  const isMobile = () => portrait.matches;
  const val = (o, k) => {
    const m = isMobile() && o.dataset['m' + k] !== undefined && o.dataset['m' + k] !== '' ? 'm' + k : k;
    return parseFloat(o.dataset[m]) || 0;
  };
  // pozycje jako zmienne CSS (--x/--y/--w i --mx/--my/--mw dla ukladu pionowego): przegladarka sama wybiera wlasciwe
  // juz przy pierwszym rysowaniu i przy obrocie telefonu – skrypt potrzebny tylko w trybie edycji i dla warstw punktow
  function setPos(el, d) {
    ['x', 'y', 'w'].forEach(k => {
      el.style.setProperty('--' + k, (parseFloat(d[k]) || 0) + '%');
      const m = d['m' + k];
      if (m !== undefined && m !== '') el.style.setProperty('--m' + k, parseFloat(m) + '%');
      else el.style.removeProperty('--m' + k);
    });
  }
  function place(o) {
    if (o.hasAttribute('data-cover')) return;
    setPos(o, o.dataset);
    o.querySelector('.obj-par').style.rotate = (parseFloat(o.dataset.rot) || 0) + 'deg';
    if (o._spots) setPos(o._spots, o.dataset);
  }
  // punkty z opisami leza w osobnej warstwie nad dymem i mgla, ulozonej dokladnie na obiekcie –
  // dzieki temu opis zawsze jest na wierzchu, a obiekt (np. podstawa rakiety) zostaje schowany w mgle.
  // W edycji punkty zostaja w obiekcie (zapis czyta je stamtad).
  if (!edit) story.querySelectorAll('.obj').forEach(o => {
    const spots = o.querySelectorAll('.hotspot');
    if (!spots.length) return;
    const layer = document.createElement('div'), img = o.querySelector('.obj-img');
    layer.className = 'hotspot-layer';
    const ratio = () => { if (img.naturalWidth) layer.style.aspectRatio = `${img.naturalWidth} / ${img.naturalHeight}`; };
    ratio(); img.addEventListener('load', ratio);
    layer.append(...spots);
    o.parentElement.append(layer);
    o._spots = layer;
  });
  const objs = s => [...s.querySelectorAll('.obj')];
  // kazda warstwa dymu kłębi się w innym tempie i fazie – nie ruszaja sie jak jedna
  story.querySelectorAll('.obj[data-loop="drift"] .obj-img, .obj[data-loop="float"] .obj-img').forEach(img => {
    img.style.setProperty('--dd', (7 + Math.random() * 5).toFixed(1) + 's');
    img.style.setProperty('--dl', (-Math.random() * 10).toFixed(1) + 's');
  });
  story.querySelectorAll('.obj[data-loop="float"]').forEach(o => {
    const img = o.querySelector('.obj-img');
    if (!o._spots) return;
    o._spots.toggleAttribute('data-float', true);
    ['--dd', '--dl'].forEach(v => o._spots.style.setProperty(v, img.style.getPropertyValue(v)));
  });
  const allObjs = () => [...story.querySelectorAll('.obj')];
  allObjs().forEach(place);

  // gwiazdy: kilkadziesiat mrugajacych punktow w gornej czesci nieba (sam CSS – tanie)
  scenes.forEach(s => {
    const n = Math.round((parseInt(s.dataset.stars, 10) || 0) * (isMobile() ? 0.5 : 1));
    const box = s.querySelector('.scene-stars');
    let html = '';
    for (let i = 0; i < n; i++) {
      const size = (Math.random() < 0.85 ? 1 + Math.random() : 2 + Math.random()).toFixed(1);
      html += `<i style="left:${(Math.random() * 100).toFixed(2)}%;top:${(Math.pow(Math.random(), 1.4) * 62).toFixed(2)}%;` +
        `--s:${size}px;--d:${(2 + Math.random() * 4).toFixed(2)}s;--dl:${(-Math.random() * 6).toFixed(2)}s"></i>`;
    }
    box.innerHTML = html;
  });

  // obrazki scen 2–5 i plomienia maja adres w data-src (pierwszy obraz strony sciaga tylko scene 1)
  function load(root) {
    root.querySelectorAll('source[data-srcset]').forEach(el => { el.srcset = el.dataset.srcset; el.removeAttribute('data-srcset'); });
    root.querySelectorAll('img[data-src]').forEach(el => {
      const url = el.dataset.src;
      // chwilowy blad sieci / restart serwera: zamiast podpisu (alt) ponawiamy pobranie, maks. 3 razy
      let tries = 0;
      el.addEventListener('error', function retry() {
        if (++tries > 3) return el.removeEventListener('error', retry);
        setTimeout(() => { el.src = url + (url.includes('?') ? '&' : '?') + 'r=' + tries; }, 800 * tries);
      });
      el.src = url; el.removeAttribute('data-src');
    });
  }
  if (edit || reduceMotion || !gsap) {
    load(story);
    story.classList.add('story--static');
    if (edit) editor();
    return;
  }

  // ---------- 2. sceny odpalane ruchem (nie przewijane) ----------
  // Historia "trzyma" strone, dopoki jest na gorze. Jeden ruch kolkiem / palcem / strzalka / klik w podpowiedz
  // odpala animacje wyjscia biezacej sceny (np. start rakiety), ktora leci juz sama w swoim tempie,
  // a potem wjezdza nastepna scena. Po ostatniej scenie strona plynnie przewija sie do oferty.
  // srodkowanie przejmuje GSAP; x/y jawnie na 0 – inaczej GSAP wczytalby -50% z CSS jako piksele i przesunal obiekt podwojnie
  gsap.set(allObjs().filter(o => !o.hasAttribute('data-cover')), { x: 0, y: 0, xPercent: -50, yPercent: -50 });
  // warstwy punktow tak samo – inaczej paralaksa (x/y z GSAP) zgubilaby srodkowanie z CSS i etykiety odjechalyby od obiektow
  gsap.set(story.querySelectorAll('.hotspot-layer'), { x: 0, y: 0, xPercent: -50, yPercent: -50 });
  story.setAttribute('data-lenis-prevent', '');   // kolko nad historia obsluguje ten skrypt, nie plynne przewijanie
  const hint = story.querySelector('.story-hint');
  const fx = { shake: 0, tremble: 0, sparks: 0 }; // sila wstrzasu, drzenia rakiety i iskier (animowane)
  let cur = 0, busy = false;
  let playing = [];                                // animacje, ktore wlasnie leca (do przyspieszenia albo pominiecia)
  let autoTw = null, hovering = false;
  let offerOpen = false, drawerOpen = false, offerTl = null;   // oferta po ostatniej scenie i panel wyceny
  let zoom = { cam: null, s: 1, x: 0, y: 0 }, unzoomTimer = 0;   // zblizenie kamery na kropke (scena z rakieta)
  let planetOpen = false;
  let sheetOpen = false;                           // opis czesci rakiety na caly ekran (telefon)                          // panel z pelna oferta pakietu (scena z planetami)
  // tryb lekki dla slabszych urzadzen: malo rdzeni / pamieci albo wymuszony (?lekko=1 – do testow)
  let lite = /[?&]lekko=1/.test(location.search) || (navigator.hardwareConcurrency || 8) <= 4 || (navigator.deviceMemory || 8) <= 3;
  if (lite) story.classList.add('story--lite');             // autoodtwarzanie: odliczanie do nastepnej sceny, kursor na punkcie

  // obrazki ukryte do startu (plomien) dekodujemy od razu – inaczej przegladarka robi to w chwili odpalenia (szarpniecie)
  // (tylko scena biezaca i nastepna – reszta sciaga sie dopiero po drodze, telefon nie pobiera 3 MB na start)
  story.classList.add('is-live');
  const warmed = new Set();
  function warm(s) {
    if (!s || warmed.has(s)) return;
    warmed.add(s);
    load(s);
    s.querySelectorAll('img:not(.rocket-flames img)').forEach(img => { if (img.decode) img.decode().catch(() => {}); });
  }
  // plomien: po zaladowaniu strony (albo przy pierwszym ruchu, jesli ktos jest szybszy)
  let flamesReady = false;
  function warmFlames() {
    if (flamesReady) return;
    flamesReady = true;
    story.querySelectorAll('.rocket-flames').forEach(load);
    const f = story.querySelector('.rocket-flames img');
    if (f && f.decode) f.decode().catch(() => {});
  }
  warm(scenes[0]);
  // nastepna scena: gdy strona juz sie zaladowala i przegladarka ma wolna chwile
  const idle = cb => (window.requestIdleCallback ? requestIdleCallback(cb, { timeout: 3000 }) : setTimeout(cb, 1200));
  const afterLoad = () => idle(() => { warmFlames(); warm(scenes[1]); });
  if (document.readyState === 'complete') afterLoad();
  else addEventListener('load', afterLoad, { once: true });

  // iskry przy starcie: lekki canvas; rysuje sie tylko, gdy cos leci (w spoczynku nie kosztuje nic)
  const sparks = makeSparks();

  // wstrzas ekranu i drzenie rakiety: losowe przesuniecie co klatke, sila z animacji
  const bodies = [...story.querySelectorAll('.rocket-body')];
  let lastShake = '', lastTremble = '';
  gsap.ticker.add(() => {
    const a = fx.shake, b = fx.tremble;
    const sh = a > 0.01 ? `translate3d(${((Math.random() - 0.5) * a * 12).toFixed(1)}px,${((Math.random() - 0.5) * a * 9).toFixed(1)}px,0)` : '';
    if (sh !== lastShake) {
      stage.style.transform = sh;
      // na czas wstrzasu pasek cookies chowa sie (nieruchomy pasek na trzesacej sie scenie wyglada, jakby to on trzepal)
      if (!sh !== !lastShake) document.documentElement.classList.toggle('is-quaking', !!sh);
      lastShake = sh;
    }
    const tr = b > 0.01 ? `translate3d(${((Math.random() - 0.5) * b * 3.5).toFixed(1)}px,0,0)` : '';
    if (tr !== lastTremble) { bodies.forEach(el => { el.style.transform = tr; }); lastTremble = tr; }
    if (!lite || fx.sparks > 0.01) sparks.frame(lite ? fx.sparks * 0.4 : fx.sparks);
  });

  function makeSparks() {
    const cv = document.createElement('canvas');
    cv.className = 'story-sparks';
    cv.setAttribute('aria-hidden', 'true');
    stage.appendChild(cv);
    const ctx = cv.getContext('2d');
    const P = [];
    let W = 0, H = 0, dpr = 1, last = 0, drawn = false;
    const size = () => {
      dpr = Math.min(devicePixelRatio || 1, 1.5);
      W = stage.clientWidth; H = stage.clientHeight;
      cv.width = Math.round(W * dpr); cv.height = Math.round(H * dpr);
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    };
    size();
    addEventListener('resize', size);
    // rozgrzewka: pierwsze rysowanie przygotowuje canvas w karcie graficznej – niech stanie sie teraz,
    // a nie w chwili odpalenia (inaczej pierwsza klatka startu trwa ok. 50 ms)
    requestAnimationFrame(() => {
      ctx.globalCompositeOperation = 'lighter';
      const g = ctx.createRadialGradient(10, 10, 0, 10, 10, 10);
      g.addColorStop(0, 'rgba(255,200,120,0.01)'); g.addColorStop(1, 'rgba(255,120,40,0)');
      ctx.fillStyle = g; ctx.fillRect(0, 0, 20, 20);
      ctx.strokeStyle = 'rgba(255,200,120,0.01)'; ctx.beginPath(); ctx.moveTo(0, 0); ctx.lineTo(5, 5); ctx.stroke();
      ctx.globalCompositeOperation = 'source-over';
      requestAnimationFrame(() => ctx.clearRect(0, 0, W, H));
    });
    return {
      frame(rate) {
        const now = performance.now(), dt = Math.min(0.05, (now - (last || now)) / 1000);
        last = now;
        if (rate <= 0.01 && !P.length) { if (drawn) { ctx.clearRect(0, 0, W, H); drawn = false; } return; }
        // zrodlo: dysze rakiety (dol obrazka), liczone na biezaco, bo rakieta sie wznosi
        let img = story.querySelector('.scene.is-active .obj-rocket .obj-img') || story.querySelector('.obj-rocket .obj-img');
        // rakieta ukryta (np. telefon, scena z kartami) ma zerowy rozmiar – bez tego iskry lecialyby z rogu ekranu
        if (img && !img.getBoundingClientRect().width) img = null;
        if (img && rate > 0.01) {
          const r = img.getBoundingClientRect(), st = stage.getBoundingClientRect();
          const x0 = r.left + r.width / 2 - st.left, y0 = r.top + r.height * 0.97 - st.top;
          const n = Math.round(rate * 9);
          for (let i = 0; i < n && P.length < 420; i++) {
            const a = Math.PI * (0.05 + Math.random() * 0.9);          // w dol i na boki
            const sp = 180 + Math.random() * 520 * rate;
            P.push({ x: x0 + (Math.random() - 0.5) * r.width * 0.6, y: y0, vx: Math.cos(a) * sp * (Math.random() < 0.5 ? -1 : 1), vy: Math.sin(a) * sp * 0.35 - Math.random() * 220, life: 0, max: 0.4 + Math.random() * 0.9 });
          }
        }
        ctx.clearRect(0, 0, W, H);
        ctx.globalCompositeOperation = 'lighter';
        // luna plomienia: swiatlo z dysz przeswietlajace dym (dym lezy nad rakieta)
        if (img && rate > 0.01) {
          const r = img.getBoundingClientRect(), st = stage.getBoundingClientRect();
          const gx = r.left + r.width / 2 - st.left, gy = r.top + r.height * 0.99 - st.top;
          const rad = r.width * (0.9 + 1.6 * rate) * (0.92 + Math.random() * 0.16);   // lekkie migotanie
          const g = ctx.createRadialGradient(gx, gy, 0, gx, gy, rad);
          g.addColorStop(0, `rgba(255,236,190,${0.75 * rate})`);
          g.addColorStop(0.35, `rgba(255,150,60,${0.45 * rate})`);
          g.addColorStop(1, 'rgba(255,110,30,0)');
          ctx.fillStyle = g;
          ctx.fillRect(gx - rad, gy - rad, rad * 2, rad * 2);
        }
        ctx.lineCap = 'round';
        for (let i = P.length - 1; i >= 0; i--) {
          const p = P[i];
          p.life += dt;
          if (p.life > p.max) { P.splice(i, 1); continue; }
          p.vy += 900 * dt;                   // grawitacja
          p.vx *= 0.985;
          p.x += p.vx * dt; p.y += p.vy * dt;
          const k = 1 - p.life / p.max;
          ctx.strokeStyle = k > 0.6 ? `rgba(255,240,200,${k})` : `rgba(255,${120 + 100 * k | 0},50,${k})`;
          ctx.lineWidth = 1 + k * 1.6;
          ctx.beginPath(); ctx.moveTo(p.x, p.y); ctx.lineTo(p.x - p.vx * 0.025, p.y - p.vy * 0.025); ctx.stroke();
        }
        ctx.globalCompositeOperation = 'source-over';
        drawn = true;
      },
    };
  }

  // kazda scena: spokojny "oddech" kamery w petli + animacje wejscia i wyjscia przygotowane z gory
  const intros = scenes.map(s => ({ land, arrive, flyby }[s.dataset.intro]?.(s) || null));
  const outros = scenes.map(s => ({ launch, depart }[s.dataset.outro]?.(s) || null));
  scenes.forEach((s, i) => { if (i) gsap.set(s, { autoAlpha: 0 }); });

  // rakieta zawieszona w kosmosie: powolne kolysanie (yPercent/rotation nie gryza sie z y przylotu i odlotu)
  const sceneLoops = scenes.map(s => [...s.querySelectorAll('.obj[data-loop="hover"] .obj-par')].map(par =>
    gsap.to(par, { yPercent: -3, rotation: 1.5, duration: 2.8, ease: 'sine.inOut', yoyo: true, repeat: -1, paused: true })));

  // paralaksa za myszka (tylko mysz): warstwa przesuwa sie tym mocniej, im wieksza jej glebia (depth)
  const movers = scenes.map(s => [...s.querySelectorAll('.scene-box > .obj')]
    .filter(o => (parseFloat(o.dataset.depth) || 0) > 0.05 && val(o, 'w') < 95)   // pasy gruntu na cala szerokosc stoja (nie odslaniaja krawedzi)
    .map(o => {
      const d = parseFloat(o.dataset.depth), els = [o, o._spots].filter(Boolean);
      return { d, x: els.map(el => gsap.quickTo(el, 'x', { duration: 1.4, ease: 'power3' })), y: els.map(el => gsap.quickTo(el, 'y', { duration: 1.4, ease: 'power3' })) };
    }));
  if (matchMedia('(pointer: fine)').matches) {
    story.addEventListener('pointermove', e => {
      if (lite) return;
      const nx = e.clientX / innerWidth - 0.5, ny = e.clientY / innerHeight - 0.5;
      movers[cur].forEach(m => { m.x.forEach(f => f(-nx * m.d * 70)); m.y.forEach(f => f(-ny * m.d * 36)); });
    });
  }

  // spadajace gwiazdy co kilka sekund na niebie biezacej sceny
  (function shoot() {
    gsap.delayedCall(5 + Math.random() * 7, shoot);
    if (lite || story.classList.contains('is-offscreen') || document.hidden) return;
    const sky = scenes[cur].querySelector('.scene-stars');
    const el = document.createElement('i');
    el.className = 'shooting-star';
    el.style.cssText = `left:${(30 + Math.random() * 60).toFixed(1)}%;top:${(4 + Math.random() * 30).toFixed(1)}%;--a:${(150 + Math.random() * 25).toFixed(0)}deg`;
    el.addEventListener('animationend', () => el.remove());
    sky.appendChild(el);
  })();

  // pasek postepu: kreska na kazda scene
  const progress = story.querySelector('.story-progress');
  const fills = scenes.map(() => { const i = document.createElement('i'), b = document.createElement('b'); i.appendChild(b); progress.appendChild(i); return b; });

  // tytuly scen: kazde slowo osobno (wejscie slowo po slowie)
  story.querySelectorAll('.scene-title .line-in').forEach(l => {
    if (l.querySelector('.w')) return;
    const words = l.textContent.trim().split(/\s+/);
    l.textContent = '';
    words.forEach((w, k) => {
      const span = document.createElement('span');
      span.className = 'w';
      span.textContent = w;
      l.append(span);
      if (k < words.length - 1) l.append(' ');
    });
  });

  enter(scenes[0], true);
  gsap.delayedCall(0.8, autoArm);

  // pomiar: jesli po zaladowaniu strony co czwarta klatka trwa dluzej niz 20 ms (< 50 kl./s),
  // przechodzimy w tryb lekki: bez ziarna, paralaksy, spadajacych gwiazd i czesci petli dymu
  const probe = () => {
    const t = []; let l = performance.now();
    const step = now => {
      t.push(now - l); l = now;
      if (t.length < 50) return requestAnimationFrame(step);
      t.sort((a, b) => a - b);
      if (t[37] > 20) { lite = true; story.classList.add('story--lite'); }   // co 4. klatka wolniejsza niz 50 kl./s
    };
    if (!lite) requestAnimationFrame(step);
  };
  // dwa pomiary: zaraz po zaladowaniu i chwile pozniej (gdy dociagnie sie scena 2)
  const probes = () => { setTimeout(probe, 1500); setTimeout(probe, 5000); };
  if (document.readyState === 'complete') probes(); else addEventListener('load', probes, { once: true });
  setupHotspots();

  // historia poza ekranem (czytasz oferte, kontakt): wszystkie petle stoja – dym, gwiazdy, ziarno, "oddech" kamery
  new IntersectionObserver(([e]) => {
    story.classList.toggle('is-offscreen', !e.isIntersecting);
    sceneLoops[cur].forEach(t => (e.isIntersecting ? t.resume() : t.pause()));
    autoSync();
  }).observe(story);

  function enter(s, first) {
    const i = scenes.indexOf(s);
    scenes.forEach(x => x.classList.toggle('is-active', x === s));
    sceneLoops.forEach((l, k) => l.forEach(t => (k === i ? t.resume() : t.pause())));
    s.querySelectorAll('.obj-rocket').forEach(r => r.classList.remove('is-firing'));
    warm(s); warm(scenes[i + 1]);
    if (intros[i]) { intros[i].timeScale(1).play(0); playing = [intros[i]]; }   // np. ladowanie rakiety
    countdown(s);
    walk(s);
    const copy = s.querySelector('.scene-copy');
    gsap.set(copy, { autoAlpha: 1, y: 0 });
    unzoom();
    copyIn(s, first ? 0.15 : 0.3);
  }

  // ---------- wejscie napisow sceny ----------
  // pasek miejscowosci wjezdza z boku, slowa tytulu wynurzaja sie spod linii (lekki obrot i rozmycie, jedno po drugim),
  // opis odslania sie od gory, przyciski i karty wlatuja po kolei. Slabe urzadzenia: bez rozmycia.
  function copyIn(s, d) {
    const blur = px => (lite ? 'blur(0px)' : `blur(${px}px)`);
    const kicker = s.querySelector('.scene-kicker');
    const words = s.querySelectorAll('.scene-title .w');
    const text = s.querySelectorAll('.scene-text');
    const items = s.querySelectorAll('.scene-cta .btn, .scene-cards-lead, .scene-card');
    if (kicker) gsap.fromTo(kicker, { autoAlpha: 0, x: -24, letterSpacing: '.22em' },
      { autoAlpha: 1, x: 0, letterSpacing: '.04em', duration: 0.9, ease: 'power3.out', delay: d });
    gsap.fromTo(words, { yPercent: 110, rotate: 5, autoAlpha: 0, filter: blur(10) },
      { yPercent: 0, rotate: 0, autoAlpha: 1, filter: 'blur(0px)', duration: 1, ease: 'power4.out', stagger: 0.06,
        delay: d + (kicker ? 0.15 : 0), clearProps: 'filter' });
    const after = d + 0.35 + words.length * 0.06;
    s.classList.remove('copy-in');
    void s.offsetWidth;                                   // restart animacji CSS slow wyroznionych
    gsap.delayedCall(after - 0.15, () => s.classList.add('copy-in'));
    gsap.fromTo(text, { autoAlpha: 0, y: 14, clipPath: 'inset(0 0 100% 0)', filter: blur(6) },
      { autoAlpha: 1, y: 0, clipPath: 'inset(0 0 0% 0)', filter: 'blur(0px)', duration: 0.9, ease: 'power3.out', delay: after,
        clearProps: 'clipPath,filter' });
    gsap.set(s.querySelectorAll('.scene-cta, .scene-cards'), { autoAlpha: 1, y: 0 });
    gsap.fromTo(items, { autoAlpha: 0, y: 22, scale: 0.96 },
      { autoAlpha: 1, y: 0, scale: 1, duration: 0.7, ease: 'back.out(1.6)', stagger: 0.08, delay: after + 0.25 });
  }

  function go(n) {
    if (busy || n === cur || n < 0) return;
    closePlanet();
    if (n > scenes.length - 1) return releaseDown();
    autoKill();
    busy = true;
    const from = scenes[cur], to = scenes[n], forward = n > cur;
    const outro = outros[cur];
    warmFlames();
    warm(to);                                       // obrazki nastepnej sceny dekoduja sie w trakcie startu
    const switchScene = () => {
      from.classList.add('is-leaving');
      gsap.to(from, { autoAlpha: 0, duration: 0.8, ease: 'power1.inOut', onComplete: () => from.classList.remove('is-leaving') });
      gsap.fromTo(to, { autoAlpha: 0 }, { autoAlpha: 1, duration: 0.8, ease: 'power1.inOut' });
      if (outros[n]) outros[n].pause(0);          // scena, do ktorej wracamy, startuje od poczatku
      cur = n;
      enter(to);
      // blokada do konca wejscia sceny (np. ladowania), zeby kolejny ruch nie przerwal animacji;
      // przyspieszone wejscie (hurry) konczy sie wczesniej i od razu zdejmuje blokade
      if (intros[n]) intros[n].eventCallback('onComplete', ready);
      const unlock = intros[n] ? (intros[n].data?.unlock ?? Math.max(0.9, intros[n].duration() - 0.6)) : 0.9;
      gsap.delayedCall(unlock, ready);
    };
    if (forward && outro) { outro.eventCallback('onComplete', switchScene).timeScale(1).play(0); playing = [outro]; }
    else switchScene();
  }

  // po ostatniej scenie: odpal jej wyjscie (np. start rakiety), a potem plynnie przewin do oferty
  // po ostatniej scenie: start rakiety, a w trakcie tlo sie rozmywa i wlatuje oferta (kafelki pakietow).
  // Z oferty ruch w dol przewija strone dalej (realizacje) – pelna sekcja Oferta byla juz pokazana w historii.
  function releaseDown() {
    if (busy) return;
    const offerEl = story.querySelector('[data-story-offer]');
    if (offerOpen || !offerEl) return scrollAway('proces');
    const outro = outros[cur];
    autoKill();
    if (outro && outro.progress() < 1) {
      busy = true;
      outro.eventCallback('onComplete', null).timeScale(1).play(0);
      playing = [outro];
      gsap.delayedCall(Math.min(1.5, outro.duration() * 0.5), openOffer);   // gdy rakieta sie wznosi
    } else openOffer();
  }
  function scrollAway(id) {
    const target = document.getElementById(id) || story.nextElementSibling;
    busy = false;
    if (window.pkLenis) window.pkLenis.scrollTo(target, { duration: 1.4 });
    else if (target) target.scrollIntoView({ behavior: 'smooth' });
  }

  // ---------- oferta w historii ----------
  const offer = story.querySelector('[data-story-offer]');
  const drawer = offer && offer.querySelector('[data-offer-drawer]');
  function buildOfferTl() {
    const s = scenes[scenes.length - 1];
    const tl = gsap.timeline({ paused: true });
    // tlo: scena rozmywa sie i ciemnieje na calym ekranie (slabe telefony: samo przyciemnienie);
    // lekkie powiekszenie chowa ciemne brzegi, ktore daje rozmycie przy krawedziach kadru
    tl.to(s.querySelector('.scene-copy'), { autoAlpha: 0, duration: 0.4 }, 0);
    tl.to(s, { scale: 1.06, filter: lite ? 'brightness(.42)' : 'blur(8px) brightness(.5)', duration: 1.3, ease: 'power2.inOut' }, 0);
    tl.fromTo(offer.querySelectorAll('.story-offer-inner > :not(.offer-grid)'), { autoAlpha: 0, y: 24 },
      { autoAlpha: 1, y: 0, duration: 0.6, ease: 'power2.out', stagger: 0.08 }, 0.5);
    // kafelki wlatuja od dolu jeden po drugim
    tl.fromTo(offer.querySelectorAll('.offer-tile'), { autoAlpha: 0, y: 110, scale: 0.88, rotationX: 18 },
      { autoAlpha: 1, y: 0, scale: 1, rotationX: 0, duration: 0.9, ease: 'back.out(1.3)', stagger: 0.11, transformPerspective: 900 }, 0.65);
    return tl;
  }
  function openOffer() {
    if (offerOpen) return;
    offerOpen = true; busy = true;
    offerTl = offerTl || buildOfferTl();
    story.classList.add('is-offer');
    offer.removeAttribute('inert'); offer.setAttribute('aria-hidden', 'false');
    offerTl.eventCallback('onReverseComplete', null);
    offerTl.eventCallback('onComplete', () => { busy = false; }).timeScale(1).play();
  }
  // powrot z oferty do ostatniej sceny (ruch w gore)
  function closeOffer() {
    if (!offerOpen) return;
    closeDrawer();
    offerOpen = false; busy = true;
    offerTl.eventCallback('onComplete', null);
    offerTl.eventCallback('onReverseComplete', () => {
      story.classList.remove('is-offer');
      offer.setAttribute('inert', ''); offer.setAttribute('aria-hidden', 'true');
      if (outros[cur]) outros[cur].pause(0);     // rakieta znow stoi przy wiezy
      enter(scenes[cur]);
      busy = false;
    }).timeScale(1.5).reverse();
  }
  // step: 1 = wybor pakietu (menu "Wycena"), 2 = narzedzia (klikniety konkretny pakiet)
  function openDrawer(id, step = 1) {
    const radio = drawer.querySelector(`[data-calc-base][value="${id}"]`);
    if (radio) { radio.checked = true; radio.dispatchEvent(new Event('change', { bubbles: true })); }
    const calc = drawer.querySelector('[data-calc]');
    if (calc) calc.dispatchEvent(new CustomEvent('calc:step', { detail: step }));
    drawer.scrollTop = 0;
    drawerOpen = true;
    offer.classList.add('drawer-open');
    drawer.removeAttribute('inert');
    // komputer: czesci wyceny wlatuja jako osobne kafelki (jak pakiety); telefon: caly panel wjezdza z prawej (CSS)
    const tiles = drawer.querySelectorAll('.eyebrow, .offer-drawer-title, .calc-steps, .calc-group, .calc-result');
    if (matchMedia('(min-width: 981px)').matches) {
      gsap.fromTo(tiles, { autoAlpha: 0, y: 80, scale: 0.92, rotationX: 14 },
        { autoAlpha: 1, y: 0, scale: 1, rotationX: 0, duration: 0.85, ease: 'back.out(1.3)', stagger: 0.09, transformPerspective: 900, delay: 0.12 });
    } else gsap.set(tiles, { clearProps: 'all' });
    setTimeout(() => drawer.querySelector('[data-offer-close]').focus({ preventScroll: true }), 60);
  }
  // "Pakiet" / "Zmien pakiet" w kalkulatorze: powrot do kafelkow pakietow
  if (drawer) drawer.addEventListener('calc:back', () => closeDrawer());
  function closeDrawer() {
    if (!drawerOpen) return;
    drawerOpen = false;
    offer.classList.remove('drawer-open');
    drawer.setAttribute('inert', '');
  }
  // ---------- menu: "Realizacje" -> scena z flagami, "Wycena" -> oferta z otwarta wycena ----------
  // Skok z dowolnego miejsca strony: przewijamy na gore, przerywamy biezaca animacje i pokazujemy scene.
  function jumpTo(n) {
    if (n < 0 || n >= scenes.length) return;
    closeDrawer();
    closePlanet();
    if (offerOpen && offerTl) {
      offerTl.pause(0);
      offerOpen = false;
      story.classList.remove('is-offer');
      offer.setAttribute('inert', ''); offer.setAttribute('aria-hidden', 'true');
    }
    autoKill();
    clearInterval(countdown.tick);
    playing.forEach(t => t.eventCallback('onComplete', null).pause());
    playing = [];
    Object.keys(fx).forEach(k => { fx[k] = 0; });
    if (outros[cur]) outros[cur].pause(0);
    const from = scenes[cur], to = scenes[n];
    if (from !== to) {
      from.classList.add('is-leaving');
      gsap.to(from, { autoAlpha: 0, duration: 0.6, onComplete: () => from.classList.remove('is-leaving') });
      gsap.fromTo(to, { autoAlpha: 0 }, { autoAlpha: 1, duration: 0.6 });
    }
    if (outros[n]) outros[n].pause(0);
    cur = n; busy = true;
    enter(to);
    if (intros[n]) intros[n].eventCallback('onComplete', ready);
    gsap.delayedCall(intros[n] ? (intros[n].data?.unlock ?? Math.max(0.9, intros[n].duration() - 0.6)) : 0.9, ready);
    if (window.scrollY > 2) {
      if (window.pkLenis) window.pkLenis.scrollTo(0, { duration: 1.2 });
      else window.scrollTo({ top: 0, behavior: 'smooth' });
    }
  }
  // bez pakietu: same kafelki pakietow (krok 1 wyceny); z pakietem: od razu kalkulator z narzedziami (krok 2)
  function navOffer(pkg = null, step = 2) {
    closePlanet();
    jumpTo(scenes.length - 1);
    gsap.delayedCall(0.35, () => {
      openOffer();
      offerTl.eventCallback('onComplete', () => { busy = false; if (pkg) openDrawer(pkg, step); });
    });
  }
  const flagsScene = scenes.findIndex(s => s.querySelector('[data-proj]'));
  const planetsScene = scenes.findIndex(s => s.querySelector('[data-offer]'));
  const navTargets = { realizacje: () => jumpTo(flagsScene), oferta: () => jumpTo(planetsScene), wycena: () => navOffer() };

  // ---------- pelna oferta pakietu: klik w planete / ksiezyc ----------
  const planetDrawer = story.querySelector('[data-planet-drawer]');
  // komputer: okno na caly ekran z cala oferta (klikniety pakiet wyrozniony); telefon: panel z jednym pakietem
  function openPlanet(id) {
    if (!planetDrawer) return;
    const offers = [...planetDrawer.querySelectorAll('[data-planet-offer]')];
    // id = klikniety pakiet (wyrozniony); bez id ("Zobacz oferte" na ostatniej scenie) – wszystkie pakiety, zaden wyrozniony
    offers.forEach(a => { a.hidden = !!id && a.dataset.planetOffer !== id; a.classList.toggle('is-picked', !!id && a.dataset.planetOffer === id); });
    planetDrawer.scrollTop = 0;
    planetOpen = true;
    planetDrawer.classList.add('is-open');
    planetDrawer.removeAttribute('inert');
    if (matchMedia('(min-width: 981px)').matches) {
      story.classList.add('planet-open');           // tlo (planety) sie rozmywa
      gsap.fromTo(planetDrawer.querySelectorAll('.eyebrow, .planet-drawer-title, [data-planet-offer], .included, .note'),
        { autoAlpha: 0, y: 70, scale: 0.94 },
        { autoAlpha: 1, y: 0, scale: 1, duration: 0.75, ease: 'back.out(1.3)', stagger: 0.07, delay: 0.08, clearProps: 'transform' });
    }
    story.querySelectorAll('.hotspot.is-open').forEach(h => h.classList.remove('is-open'));
    setTimeout(() => planetDrawer.querySelector('[data-planet-close]').focus({ preventScroll: true }), 60);
    autoSync();
  }
  function closePlanet() {
    if (!planetOpen) return;
    planetOpen = false;
    story.classList.remove('planet-open');
    planetDrawer.classList.remove('is-open');
    planetDrawer.setAttribute('inert', '');
    autoSync();
  }
  story.querySelectorAll('[data-offer-open]').forEach(b => b.addEventListener('click', e => {
    e.stopPropagation();
    openPlanet(b.dataset.offerOpen);
  }));
  if (planetDrawer) {
    planetDrawer.addEventListener('click', e => {
      const calc = e.target.closest('[data-offer-calc]');
      if (calc) return navOffer(calc.dataset.offerCalc, 2);
      if (e.target.closest('[data-planet-close]') || e.target === planetDrawer) closePlanet();
    });
    // klik obok panelu (ale nie w kolejna planete) zamyka go
    document.addEventListener('click', e => {
      if (planetOpen && !e.target.closest('[data-planet-drawer], [data-offer-id], [data-open-offer]')) closePlanet();
    });
    addEventListener('keydown', e => { if (e.key === 'Escape') closePlanet(); });
  }
  // przechwycenie przed main.js (tam linki #... przewijaja do sekcji)
  document.addEventListener('click', e => {
    const a = e.target.closest && e.target.closest('a[href*="#"]');
    if (!a || a.pathname !== location.pathname) return;
    // "Zobacz oferte" na ostatniej scenie: to samo okno co po kliknieciu planety (wszystkie pakiety)
    if (a.hasAttribute('data-open-offer') && planetDrawer) {
      e.preventDefault(); e.stopImmediatePropagation();
      autoKill(); openPlanet(null);
      return;
    }
    const go = navTargets[a.hash.slice(1)];
    if (!go) return;
    e.preventDefault();
    e.stopImmediatePropagation();
    document.body.classList.remove('nav-open');                      // menu na telefonie
    document.querySelector('.nav-toggle')?.setAttribute('aria-expanded', 'false');
    history.replaceState(null, '', a.hash);
    go();
  }, true);
  // wejscie na strone z adresem /#realizacje albo /#wycena (np. z innej podstrony)
  if (navTargets[location.hash.slice(1)]) setTimeout(navTargets[location.hash.slice(1)], 400);

  if (offer) {
    offer.addEventListener('click', e => {
      const pick = e.target.closest('[data-offer-pick]');
      if (pick) return openDrawer(pick.dataset.offerPick, 2);
      if (e.target.closest('[data-offer-close]') || e.target.closest('[data-calc-send]')) return closeDrawer();
      if (drawerOpen && (e.target === drawer || !e.target.closest('[data-offer-drawer]'))) closeDrawer();   // klik obok
    });
    addEventListener('keydown', e => { if (e.key === 'Escape') closeDrawer(); });
  }

  // scena gotowa (wejscie skonczone albo prawie): zdejmij blokade i zacznij odliczanie do nastepnej
  function ready() {
    if (!busy) return;
    busy = false;
    autoArm();
  }

  // ---------- autoodtwarzanie: po ok. 7 s w spoczynku historia sama idzie dalej ----------
  // Wstrzymane, gdy kursor jest na punkcie / opis otwarty / otwarty podglad projektu / historia poza ekranem
  // albo karta przegladarki w tle. Ostatnia scena i sceny z "stay" w scenes.json (planety) czekaja na uzytkownika.
  const DWELL = 7;
  function hold() {
    return hovering || story.classList.contains('is-offscreen') || document.hidden
      || planetOpen || sheetOpen || !!story.querySelector('.hotspot.is-open') || !!document.querySelector('dialog[open]');
  }
  function autoKill() { if (autoTw) { autoTw.kill(); autoTw = null; } }
  function autoArm() {
    autoKill();
    fills.forEach((f, i) => gsap.set(f, { scaleX: i < cur ? 1 : 0 }));
    if (cur >= scenes.length - 1) { gsap.set(fills[cur], { scaleX: 1 }); return; }
    if (isMobile() && scenes[cur].dataset.cards) return;
    if (scenes[cur].hasAttribute('data-stay')) return;   // np. planety: czeka na uzytkownika, zeby opis nie zniknal w trakcie czytania
    autoTw = gsap.fromTo(fills[cur], { scaleX: 0 }, { scaleX: 1, duration: DWELL, ease: 'none', onComplete: advance });
    autoSync();
  }
  function advance() {
    if (hold() || busy || !atTop()) { autoTw = gsap.delayedCall(1, advance); return; }
    autoTw = null;
    next();
  }
  function autoSync() { if (autoTw) (hold() ? autoTw.pause() : autoTw.resume()); }
  story.addEventListener('pointerover', e => { hovering = !!e.target.closest('.hotspot'); autoSync(); });
  story.addEventListener('pointerleave', () => { hovering = false; autoSync(); });
  document.addEventListener('visibilitychange', autoSync);
  document.addEventListener('click', () => setTimeout(autoSync, 0));          // otwarcie / zamkniecie opisu lub podgladu
  document.getElementById('project-dialog')?.addEventListener('close', autoSync);

  // postac idzie w glab sceny (w strone rakiety): powolny marsz z lekkim kolysaniem krokow
  function walk(s) {
    s.querySelectorAll('.obj[data-loop="walk"] .obj-par').forEach(par => {
      gsap.killTweensOf(par);
      gsap.fromTo(par, { xPercent: 0, scale: 1 }, { xPercent: 70, scale: 0.84, duration: 24, ease: 'none' });
      gsap.fromTo(par, { yPercent: 0 }, { yPercent: -1.4, duration: 0.45, ease: 'sine.inOut', yoyo: true, repeat: 51 });
    });
  }

  // kolejny ruch w trakcie animacji: dokoncz ja 4x szybciej (zamiast kazac czekac)
  function hurry() {
    playing.forEach(t => { if (t.isActive()) t.timeScale(4); });
  }

  // "Pomin intro": zatrzymaj biezaca animacje, zostaw scene w spoczynku i przewin do czatu "O mnie".
  // Po powrocie na gore historia rusza dalej od tej sceny.
  function skip() {
    autoKill();
    clearInterval(countdown.tick);
    playing.forEach(t => t.eventCallback('onComplete', null));
    playing = [];
    if (outros[cur]) outros[cur].pause(0);
    if (intros[cur]) intros[cur].progress(1).pause();
    Object.keys(fx).forEach(k => { if (typeof fx[k] === 'number') fx[k] = 0; });
    busy = false;
    // cel: czat "O mnie", ustawiony tak jak po kliknieciu "O mnie" w menu (tuz pod naglowkiem)
    const target = document.querySelector('[data-chat]') || story.nextElementSibling;
    if (!target) return;
    const headerH = parseFloat(getComputedStyle(document.documentElement).getPropertyValue('--header-h')) || 68;
    const top = target.getBoundingClientRect().top + scrollY - headerH - (innerWidth < 860 ? 12 : 20);
    if (window.pkLenis) window.pkLenis.scrollTo(top, { duration: 1.2 });
    else window.scrollTo({ top, behavior: 'smooth' });
  }
  const skipBtn = story.querySelector('.story-skip');
  if (skipBtn) { skipBtn.hidden = false; skipBtn.addEventListener('click', skip); }

  // powrot na gore strony: scena wraca do stanu wyjsciowego (rakieta znow stoi na wiezy)
  addEventListener('scroll', () => {
    if (busy || offerOpen || window.scrollY > innerHeight * 0.6) return;
    const outro = outros[cur];
    if (outro && outro.progress() === 1 && window.scrollY > 2) return;
    if (outro && outro.progress() === 1) { outro.pause(0); enter(scenes[cur]); autoArm(); }
  }, { passive: true });

  const atTop = () => window.scrollY <= 2 && !document.querySelector('dialog[open]');
  const next = () => go(cur + 1);
  const prev = () => (offerOpen ? closeOffer() : go(cur - 1));

  // nasluch w fazie przechwytywania + stopImmediatePropagation: przy gorze strony kolko obsluguje
  // tylko historia – plynne przewijanie (Lenis) nie dostaje zdarzenia i nie rusza strony w trakcie animacji
  let lastWheel = 0;
  addEventListener('wheel', e => {
    if (!atTop()) return;
    if (drawerOpen || planetOpen || sheetOpen) {
      if (!e.target.closest || !e.target.closest('[data-offer-drawer], [data-planet-drawer], [data-hs-sheet]')) { e.preventDefault(); e.stopImmediatePropagation(); }
      return;
    }
    const now = performance.now(), newGesture = now - lastWheel > 250;
    lastWheel = now;
    if (e.deltaY < 0 && cur === 0 && !busy) return;
    e.preventDefault();
    e.stopImmediatePropagation();
    // w trakcie animacji strona stoi; nowy ruch (nie "rozped" gladzika z tego samego gestu) ja przyspiesza
    if (busy) { if (newGesture && e.deltaY > 0) hurry(); return; }
    if (!e.deltaY) return;
    e.deltaY > 0 ? next() : prev();                 // najmniejszy ruch kolkiem / gladzikiem odpala scene
  }, { passive: false, capture: true });

  addEventListener('keydown', e => {
    if (!atTop() || drawerOpen || planetOpen || sheetOpen || e.target.closest('input, textarea, select, button')) return;
    if (['ArrowDown', 'PageDown', ' '].includes(e.key)) { e.preventDefault(); busy ? hurry() : next(); }
    else if (['ArrowUp', 'PageUp'].includes(e.key) && (cur > 0 || offerOpen)) { e.preventDefault(); prev(); }
  });

  let touchY = null;
  story.addEventListener('touchstart', e => { touchY = e.touches[0].clientY; }, { passive: true });
  story.addEventListener('touchmove', e => {
    if ((drawerOpen || planetOpen) && e.target.closest('[data-offer-drawer], [data-planet-drawer]')) return;   // panele przewijaja sie palcem
    if (atTop() && touchY !== null) e.preventDefault();
  }, { passive: false });
  story.addEventListener('touchend', e => {
    if (touchY === null) return;
    if (drawerOpen || planetOpen) { touchY = null; return; }
    const dy = touchY - e.changedTouches[0].clientY;
    touchY = null;
    if (!atTop() || Math.abs(dy) < 12) return;     // wystarczy lekkie przesuniecie palcem
    if (busy) { if (dy > 0) hurry(); return; }
    dy > 0 ? next() : prev();
  });
  if (hint) { hint.style.pointerEvents = 'auto'; hint.style.cursor = 'pointer'; hint.addEventListener('click', next); }

  // ---------- 3–4. scenariusz "launch": start rakiety (ok. 3 s, odtwarzany w calosci) ----------
  function launch(s) {
    const rocket = s.querySelector('.obj-rocket');
    const par = rocket.querySelector('.obj-par');
    const flames = rocket.querySelector('.rocket-flames');
    const smoke = s.querySelectorAll('.obj[data-id^="dym"], .obj[data-id^="pyl"], .obj[data-id^="mgla"]');   // dym na Ziemi, pyl i mgla na planetach
    const copy = s.querySelector('.scene-copy');
    const spots = s.querySelectorAll('.hotspot');
    const tl = gsap.timeline({ paused: true });

    tl.to(hint, { autoAlpha: 0, duration: 0.25 }, 0);
    tl.add(() => rocket.classList.add('is-firing'), 0.001);
    if (spots.length) tl.to(spots, { autoAlpha: 0, duration: 0.2 }, 0);
    tl.to(copy, { y: -70, autoAlpha: 0, duration: 0.6, ease: 'power1.in' }, 0.3);

    // 1) od razu po ruchu: rakieta drzy, z dysz bucha maly plomien z iskrami, dym gestnieje
    tl.fromTo(fx, { tremble: 0, sparks: 0 }, { tremble: 0.7, sparks: 0.35, duration: 0.25 }, 0);
    // plomien "prawie niewidoczny" (0.001), a nie ukryty – przegladarka ma go gotowego i nie rysuje od zera w chwili odpalenia
    tl.fromTo(flames, { scaleY: 0.05, opacity: 0.001 }, { scaleY: 0.4, opacity: 1, duration: 0.3, ease: 'power2.out' }, 0.03);
    if (smoke.length) tl.fromTo(smoke, { autoAlpha: 0.85, scaleX: 0.85, scaleY: 0.8 }, { autoAlpha: 0.95, scaleX: 1, scaleY: 0.95, duration: 0.45 }, 0.05);

    // 2) zaplon: plomien rosnie, dym wybucha na boki, sypia sie iskry, ekran sie trzesie
    tl.to(flames, { scaleY: 1, duration: 0.35, ease: 'power2.out' }, 0.55);
    if (smoke.length) tl.to(smoke, { autoAlpha: 1, scaleX: 1.45, scaleY: 1.15, duration: 1.3, ease: 'power2.out' }, 0.55);
    tl.to(fx, { tremble: 1, sparks: 1, duration: 0.2 }, 0.55);
    tl.fromTo(fx, { shake: 0 }, { shake: 1, duration: 0.2 }, 0.6);

    // 3) odlot: rakieta przyspiesza w gore i znika za kadrem, wstrzas i iskry slabna
    // przy oderwaniu rakieta z plomieniem wychodzi przed dym i grunt (wczesniej dym zaslania jej podstawe)
    tl.set(rocket, { zIndex: 60 }, 0.9);
    tl.fromTo(par, { y: 0 }, { y: () => -innerHeight * 1.6, duration: 2.1, ease: 'power2.in' }, 0.95);
    tl.to(flames, { scaleY: 1.35, duration: 0.8 }, 1.0);
    tl.to(fx, { shake: 0.35, tremble: 0.25, duration: 0.6 }, 1.3);
    tl.to(fx, { sparks: 0, duration: 1.2 }, 1.5);
    tl.to(fx, { shake: 0, tremble: 0, duration: 0.8 }, 2.2);
    if (smoke.length) tl.to(smoke, { scaleX: 1.7, scaleY: 1.35, autoAlpha: 0.75, duration: 1.4 }, 1.6);
    return tl;
  }

  // ---------- scenariusz "land": rakieta laduje z gory na planecie (ok. 3 s) ----------
  function land(s) {
    const rocket = s.querySelector('.obj-rocket');
    const par = rocket.querySelector('.obj-par');
    const flames = rocket.querySelector('.rocket-flames');
    const dust = s.querySelectorAll('.obj[data-id^="pyl"], .obj[data-id^="mgla"]');   // pojawia sie dopiero przy przyziemieniu
    const spots = s.querySelectorAll('.hotspot');
    const tl = gsap.timeline({ paused: true });

    tl.add(() => rocket.classList.add('is-firing'), 0.001);
    tl.add(() => rocket.classList.remove('is-firing'), 2.25);
    tl.set(rocket, { zIndex: 60 }, 0);              // w locie przed pylem; po wyladowaniu pyl znow zaslania podstawe
    // opadanie: rakieta wlatuje z gory na pelnym ciagu i zwalnia nad gruntem
    tl.fromTo(par, { y: () => -innerHeight * 1.3 }, { y: 0, duration: 1.9, ease: 'power3.out' }, 0);
    tl.fromTo(flames, { scaleY: 1.2, opacity: 1 }, { scaleY: 0.45, duration: 1.7, ease: 'power1.in' }, 0);
    tl.fromTo(fx, { sparks: 0, tremble: 0.3 }, { sparks: 0.25, tremble: 0.5, duration: 0.6 }, 1.0);
    if (dust.length) tl.fromTo(dust, { autoAlpha: 0, scaleX: 0.5, scaleY: 0.4 }, { autoAlpha: 1, scaleX: 1.25, scaleY: 1.1, duration: 1.2, ease: 'power2.out' }, 1.3);
    // przyziemienie: lekki wstrzas, plomien gasnie, pyl opada
    tl.fromTo(fx, { shake: 0 }, { shake: 0.4, duration: 0.12 }, 1.75);
    tl.to(fx, { shake: 0, tremble: 0, sparks: 0, duration: 0.5 }, 1.9);
    tl.to(flames, { scaleY: 0.05, opacity: 0.001, duration: 0.35, ease: 'power2.in' }, 1.85);
    tl.set(rocket, { zIndex: rocket.style.zIndex }, 2.0);   // powrot do pierwotnej kolejnosci warstw (pusta wartosc schowalaby rakiete za tlem)
    if (dust.length) tl.to(dust, { scaleX: 1.05, scaleY: 1, autoAlpha: 1, duration: 1.4, ease: 'sine.out' }, 2.4);
    // punkty na czesciach rakiety zapalaja sie po kolei od czubka
    if (spots.length) tl.fromTo(spots, { autoAlpha: 0, scale: 0.4 }, { autoAlpha: 1, scale: 1, duration: 0.4, ease: 'back.out(2)', stagger: 0.12 }, 2.1);
    return tl;
  }

  // ---------- odliczanie "T-10 … START" w ostatniej scenie; po zerze przycisk startu pulsuje ----------
  function countdown(s) {
    clearInterval(countdown.tick);
    const el = s.querySelector('[data-countdown]');
    if (!el) return;
    const num = el.querySelector('span'), btn = s.querySelector('.btn-launch');
    let n = 10;
    el.classList.remove('is-zero'); num.textContent = n;
    if (btn) btn.classList.remove('is-ready');
    countdown.tick = setInterval(() => {
      n -= 1;
      if (n > 0) { num.textContent = n; return; }
      clearInterval(countdown.tick);
      el.classList.add('is-zero'); num.textContent = '0 · start';
      if (btn) btn.classList.add('is-ready');
    }, 1000);
  }

  // ---------- scenariusze w kosmosie: rakieta przechylona (rot) leci wzdluz swojej osi ----------
  // przesuniecie y warstwy z rakieta dziala w jej obroconym ukladzie: y > 0 = "za" rakieta, y < 0 = przed nia
  function far() { return Math.hypot(innerWidth, innerHeight) * 1.1; }

  // "arrive": rakieta wlatuje z dolu kadru na pelnym ciagu, hamuje i zawisa; potem zapalaja sie pakiety
  function arrive(s) {
    const rocket = s.querySelector('.obj-rocket');
    const spots = s.querySelectorAll('.hotspot');
    const tl = gsap.timeline({ paused: true });
    if (rocket) {
      const par = rocket.querySelector('.obj-par'), flames = rocket.querySelector('.rocket-flames');
      tl.add(() => rocket.classList.add('is-firing'), 0.001);
      tl.fromTo(par, { y: () => far() }, { y: 0, duration: 2.2, ease: 'power3.out' }, 0);
      tl.fromTo(flames, { scaleY: 1.3, opacity: 1 }, { scaleY: 0.45, duration: 2.0, ease: 'power1.in' }, 0);
      tl.fromTo(fx, { tremble: 0.5 }, { tremble: 0, duration: 2.0 }, 0);
    }
    if (spots.length) tl.fromTo(spots, { autoAlpha: 0, y: 14 }, { autoAlpha: 1, y: 0, duration: 0.6, ease: 'power2.out', stagger: 0.15 }, rocket ? 1.4 : 0.4);
    return tl;
  }

  // "flyby": rakieta powoli przelatuje po przekatnej ekranu – z lewego dolnego rogu do prawego gornego – i znika;
  // w tym czasie zapalaja sie punkty sceny. Pochylenie liczone z proporcji ekranu (komputer i telefon maja inna przekatna),
  // a rakieta (x/y w scenes.json) stoi na srodku tej przekatnej.
  function flyby(s) {
    const rocket = s.querySelector('.obj-rocket');
    const spots = s.querySelectorAll('.hotspot');
    const tl = gsap.timeline({ paused: true });
    tl.data = { unlock: 2 };                        // wolny przelot nie blokuje przewijania – po 2 s mozna isc dalej
    if (rocket) {
      const par = rocket.querySelector('.obj-par'), flames = rocket.querySelector('.rocket-flames');
      const D = 9;
      const half = () => Math.hypot(innerWidth, innerHeight) * 0.62;   // pol przekatnej + dlugosc rakiety: start i koniec poza kadrem
      tl.add(() => {
        par.style.rotate = (Math.atan2(innerWidth, innerHeight) * 180 / Math.PI).toFixed(1) + 'deg';
        rocket.classList.add('is-firing');
      }, 0.001);
      tl.fromTo(par, { y: () => half() }, { y: () => -half(), duration: D, ease: 'none' }, 0);
      tl.fromTo(flames, { scaleY: 1.15, opacity: 1 }, { scaleY: 1.25, duration: D, ease: 'none' }, 0);
      tl.add(() => rocket.classList.remove('is-firing'), D);
    }
    if (spots.length) tl.fromTo(spots, { autoAlpha: 0, y: 14 }, { autoAlpha: 1, y: 0, duration: 0.6, ease: 'power2.out', stagger: 0.15 }, 1.2);
    return tl;
  }

  // "depart": pakiety gasna, plomien rosnie, rakieta przyspiesza i znika w glebi kosmosu
  function depart(s) {
    const rocket = s.querySelector('.obj-rocket');
    const spots = s.querySelectorAll('.hotspot');
    const copy = s.querySelector('.scene-copy');
    const tl = gsap.timeline({ paused: true });
    tl.to(hint, { autoAlpha: 0, duration: 0.25 }, 0);
    if (spots.length) tl.to(spots, { autoAlpha: 0, duration: 0.25 }, 0);
    tl.to(copy, { y: -70, autoAlpha: 0, duration: 0.6, ease: 'power1.in' }, 0.2);
    if (rocket) {
      const par = rocket.querySelector('.obj-par'), flames = rocket.querySelector('.rocket-flames');
      tl.add(() => rocket.classList.add('is-firing'), 0.001);
      tl.fromTo(flames, { scaleY: 0.45, opacity: 1 }, { scaleY: 1.4, duration: 0.5, ease: 'power2.out' }, 0);
      tl.fromTo(fx, { tremble: 0 }, { tremble: 0.8, duration: 0.3 }, 0);
      tl.fromTo(par, { y: 0 }, { y: () => -far(), duration: 1.8, ease: 'power2.in' }, 0.35);
      tl.to(fx, { tremble: 0, duration: 0.6 }, 1.5);
    }
    return tl;
  }

  // ---------- punkty z opisami (najechanie myszka, klawiatura, dotyk) ----------
  function setupHotspots() {
    const all = [...story.querySelectorAll('.hotspot')];
    const close = except => all.forEach(h => { if (h !== except) h.classList.remove('is-open'); });
    // opis po tej stronie punktu, gdzie jest miejsce (najpierw w prawo – z lewej stoi tytul);
    // gdy nie miesci sie z zadnej strony (telefon), dosuwamy go do krawedzi ekranu
    // opis po lewej w miejscu tytulu sceny (komputer): czesci rakiety, planety / ksiezyce i flagi realizacji
    const copySide = () => !isMobile();
    const fit = (h, zoomed) => {
      const card = h.querySelector('.hotspot-card'), r = h.getBoundingClientRect(), w = card.offsetWidth, m = 12;
      // planety / ksiezyce (komputer): opis zawsze po lewej, w miejscu tytulu sceny (tytul znika przy najechaniu – CSS)
      const title = copySide(h) && h.closest('.scene').querySelector('.scene-title');
      h.classList.toggle('to-copy', !!title);
      if (title) {
        h.classList.remove('to-left');
        const k = r.height / h.offsetHeight || 1;
        const t = title.getBoundingClientRect(), b = h.closest('.scene').querySelector('.scene-text').getBoundingClientRect();
        const ch = card.offsetHeight * k, header = document.querySelector('.site-header');
        const minTop = (header ? header.getBoundingClientRect().bottom : 0) + m + 28;   // + miejsce na napis nad ramka
        const want = Math.max(minTop, Math.min((t.top + b.bottom) / 2 - ch / 2, innerHeight - m - ch));   // srodek bloku tytul + tekst
        const natLeft = r.right + 18 * k, natTop = r.top + r.height / 2 - ch / 2;
        h.style.setProperty('--shift', `${((t.left - natLeft) / k).toFixed(0)}px`);
        h.style.setProperty('--vshift', `${((want - natTop) / k).toFixed(0)}px`);
        return;
      }
      const right = innerWidth - r.right - 18 - m, left = r.left - 18 - m;
      const toLeft = right < w && left > right;
      h.classList.toggle('to-left', toLeft);
      const room = toLeft ? left : right;
      h.style.setProperty('--shift', room >= w ? '0px' : `${(toLeft ? w - room : room - w).toFixed(0)}px`);
      // telefon: tekst sceny jest nad rakieta – opis gornych punktow zjezdza pod niego;
      // komputer: opis nie wchodzi pod naglowek ani pod dolna krawedz (niskie ekrany, np. 1366x768)
      const text = isMobile() && h.closest('.scene').querySelector('.scene-text');
      // k = skala opisu na ekranie (kamera przybliza scene wokol kropki – kropka stoi, opis rosnie)
      const header = document.querySelector('.site-header'), cam = h.closest('.scene-cam');
      const k = (r.height / h.offsetHeight || 1) * (zoomed && !reduceMotion ? ZOOM / (zoom.cam === cam ? zoom.s : 1) : 1);
      const cy = r.top + r.height / 2, h0 = card.offsetHeight * k, top = cy - h0 / 2;
      const min = Math.max(text ? text.getBoundingClientRect().bottom + 10 : m, header ? header.getBoundingClientRect().bottom + m : m);
      const want = Math.max(min, Math.min(top, innerHeight - m - h0));
      h.style.setProperty('--vshift', `${((want - top) / k).toFixed(0)}px`);
    };
    // opis planety po lewej: klasa od razu (nie dopiero przy najechaniu), zeby animacja wejscia miala stan poczatkowy
    const markCopySide = () => all.forEach(h => h.classList.toggle('to-copy', copySide(h)));
    markCopySide();
    addEventListener('resize', markCopySide);
    all.forEach(h => {
      h.addEventListener('pointerenter', e => fit(h, e.pointerType === 'mouse' && !h.dataset.offerId && !h.matches('.hotspot--project')));
      h.addEventListener('focus', () => fit(h));
      // dotyk: pierwsze stukniecie otwiera opis, drugie zamyka; mysz i Tab dzialaja przez :hover / :focus-visible
      if (h.matches('.hotspot--project')) return;   // flaga: klik otwiera podglad projektu (main.js)
      if (h.dataset.offerId) {                       // planeta / ksiezyc: klik wysuwa pelna oferte pakietu
        h.addEventListener('click', e => { e.stopPropagation(); close(); openPlanet(h.dataset.offerId); });
        return;
      }
      h.addEventListener('click', e => {
        e.stopPropagation();
        if (isMobile()) { close(); openSheet(h); return; }   // telefon: opis na caly ekran z krzyzykiem
        close(h); fit(h, !h.classList.contains('is-open'));
        if (h.classList.toggle('is-open')) zoomTo(h); else unzoom();
      });
      h.addEventListener('pointerenter', e => { if (e.pointerType === 'mouse') { clearTimeout(unzoomTimer); unzoomTimer = 0; zoomTo(h); } });
    });
    // mysz nad scena, ale nie nad kropka (i nic nie jest otwarte stuknieciem) -> kamera wraca po chwili
    story.addEventListener('pointermove', e => {
      if (e.pointerType !== 'mouse' || !zoom.cam) return;
      if (e.target.closest('.hotspot') || story.querySelector('.hotspot.is-open')) { clearTimeout(unzoomTimer); unzoomTimer = 0; }
      else if (!unzoomTimer) unzoomTimer = setTimeout(unzoom, 220);
    });
    document.addEventListener('click', () => { close(); unzoom(); });
    addEventListener('keydown', e => { if (e.key === 'Escape') { close(); unzoom(); } });
  }

  // ---------- telefon: opis czesci rakiety na caly ekran ----------
  // Karta przy kropce jest na telefonie za mala i lezy w "kamerze" sceny, wiec tresc kopiujemy do osobnego
  // panelu na calym ekranie (poza historia). Zamyka krzyzyk w prawym gornym rogu, Esc albo "wstecz" w telefonie.
  let sheet = null;
  function openSheet(h) {
    if (!sheet) {
      sheet = document.createElement('div');
      sheet.className = 'hs-sheet';
      sheet.setAttribute('data-hs-sheet', '');
      sheet.setAttribute('role', 'dialog');
      sheet.setAttribute('aria-modal', 'true');
      sheet.innerHTML = '<button type="button" class="hs-sheet-close" aria-label="Zamknij opis">×</button><div class="hs-sheet-body"></div>';
      document.body.appendChild(sheet);
      sheet.querySelector('.hs-sheet-close').addEventListener('click', closeSheet);
      addEventListener('keydown', e => { if (e.key === 'Escape') closeSheet(); });
    }
    const body = sheet.querySelector('.hs-sheet-body');
    body.innerHTML = h.querySelector('.hotspot-card').innerHTML;
    body.setAttribute('aria-label', h.querySelector('.visually-hidden')?.textContent || 'Opis');
    sheetOpen = true;
    sheet.scrollTop = 0;
    document.documentElement.classList.add('sheet-open');
    requestAnimationFrame(() => sheet.classList.add('is-open'));
    setTimeout(() => sheet.querySelector('.hs-sheet-close').focus({ preventScroll: true }), 60);
    autoSync();
  }
  function closeSheet() {
    if (!sheetOpen) return;
    sheetOpen = false;
    sheet.classList.remove('is-open');
    document.documentElement.classList.remove('sheet-open');
    autoSync();
  }

  // ---------- zblizenie kamery na kropke ----------
  // Kamera powieksza scene wokol samej kropki: kropka zostaje dokladnie pod kursorem (najechanie sie nie gubi),
  // a reszta rosnie dookola. Przejscie miedzy kropkami przesuwa kamere plynnie. Kropka i opis nie rosna razem
  // z kamera (CSS: skala odwrotna), wiec tekst zostaje ostry i miesci sie na ekranie.
  const ZOOM = 1.4;
  function zoomTo(h) {
    if (reduceMotion) return;
    const cam = h.closest('.scene-cam');
    if (zoom.cam && zoom.cam !== cam) unzoom();
    const W = cam.clientWidth, H = cam.clientHeight, ox = 0.73 * W, oy = 0.85 * H;   // transform-origin kamery
    const r = h.getBoundingClientRect(), base = cam.parentElement.getBoundingClientRect();
    const tx = r.left + r.width / 2 - base.left, ty = r.top + r.height / 2 - base.top;   // kropka teraz na ekranie
    const s0 = zoom.cam === cam ? zoom.s : 1, x0 = zoom.cam === cam ? zoom.x : 0, y0 = zoom.cam === cam ? zoom.y : 0;
    const px = ox + (tx - ox - x0) / s0, py = oy + (ty - oy - y0) / s0;                 // kropka bez zblizenia
    zoom = { cam, s: ZOOM, x: tx - ox - ZOOM * (px - ox), y: ty - oy - ZOOM * (py - oy) };
    cam.style.setProperty('--zs', zoom.s);
    cam.style.setProperty('--zx', zoom.x.toFixed(1) + 'px');
    cam.style.setProperty('--zy', zoom.y.toFixed(1) + 'px');
    cam.closest('.scene').classList.add('is-zoomed');
  }
  function unzoom() {
    clearTimeout(unzoomTimer);
    unzoomTimer = 0;
    if (!zoom.cam) return;
    ['--zs', '--zx', '--zy'].forEach(v => zoom.cam.style.removeProperty(v));
    zoom.cam.closest('.scene').classList.remove('is-zoomed');
    zoom = { cam: null, s: 1, x: 0, y: 0 };
  }

  // ---------- 5. tryb edycji ----------
  function editor() {
    let cur = 0, sel = null, drag = null;
    const show = i => {
      cur = (i + scenes.length) % scenes.length;
      scenes.forEach((s, k) => s.classList.toggle('is-active', k === cur));
      fillScene();
    };
    const panel = document.createElement('div');
    panel.className = 'story-editor';
    const sel_ = (f, opts) => `<select data-f="${f}">${opts.map(o => `<option value="${o}">${o || '—'}</option>`).join('')}</select>`;
    panel.innerHTML = `
      <h4>Edycja scen <span data-se-mode></span></h4>
      <p class="se-hint">Przeciągnij warstwę. Kółko = rozmiar, Shift + kółko = obrót. Na wąskim oknie (&lt; 720 px) ustawiasz pozycje dla telefonu.</p>
      <div class="se-btns"><button type="button" data-se="prev">← scena</button><button type="button" data-se="next">scena →</button><span data-se-scene></span></div>
      <div class="se-row">
        <label class="se-full">Tytuł (linie oddziel |)<input data-sc="title"></label>
        <label class="se-full">Tekst<textarea data-sc="text" rows="3"></textarea></label>
      </div>
      <h4>Warstwa <span data-se-obj>– kliknij warstwę</span></h4>
      <div class="se-row">
        <label class="se-full">Plik (w static/)<input data-f="src"></label>
        <label>x %<input type="number" step="0.5" data-f="x"></label>
        <label>y %<input type="number" step="0.5" data-f="y"></label>
        <label>szerokość %<input type="number" step="0.2" data-f="w"></label>
        <label>obrót °<input type="number" step="1" data-f="rot"></label>
        <label>głębia 0–1<input type="number" step="0.05" min="0" max="1" data-f="depth"></label>
        <label>mieszanie${sel_('blend', ['', 'screen', 'lighten', 'multiply', 'overlay', 'soft-light'])}</label>
        <label>maska${sel_('mask', ['', 'radial', 'fade-bottom', 'fade-top'])}</label>
        <label>pętla${sel_('loop', ['', 'drift', 'pulse', 'float', 'hover', 'walk'])}</label>
        <label class="se-full">filtr CSS<input data-f="filter" placeholder="np. brightness(.7)"></label>
        <label class="se-full">opis (alt)<input data-f="alt"></label>
      </div>
      <div class="se-btns">
        <button type="button" data-se="front">na wierzch</button><button type="button" data-se="back">pod spód</button>
        <button type="button" data-se="del">usuń</button><button type="button" data-se="add">+ warstwa</button>
      </div>
      <div class="se-btns"><button type="button" class="se-primary" data-se="save">Zapisz do scenes.json</button></div>
      <p class="se-status" data-se-status></p>`;
    document.body.appendChild(panel);
    const $ = q => panel.querySelector(q);
    const status = msg => { $('[data-se-status]').textContent = msg; };
    const key = k => (isMobile() && ['x', 'y', 'w'].includes(k) ? 'm' + k : k);

    function fillScene() {
      const s = scenes[cur];
      $('[data-se-scene]').textContent = `${cur + 1} / ${scenes.length} · ${s.dataset.scene}`;
      $('[data-se-mode]').textContent = isMobile() ? '(telefon)' : '(komputer)';
      $('[data-sc="title"]').value = s.dataset.title || '';
      $('[data-sc="text"]').value = s.querySelector('.scene-text').textContent;
      select(null);
    }
    function select(o) {
      story.querySelectorAll('.obj.is-selected').forEach(x => x.classList.remove('is-selected'));
      sel = o;
      $('[data-se-obj]').textContent = o ? (o.dataset.id || o.dataset.src.split('/').pop()) : '– kliknij warstwę';
      panel.querySelectorAll('[data-f]').forEach(inp => {
        const f = inp.dataset.f;
        inp.disabled = !o;
        if (!o) { inp.value = ''; return; }
        if (f === 'alt') inp.value = o.querySelector('.obj-img').alt;
        else if (['x', 'y', 'w'].includes(f)) inp.value = val(o, f);
        else inp.value = o.dataset[f] ?? '';
      });
      if (o) o.classList.add('is-selected');
    }
    function setField(o, f, v) {
      if (f === 'alt') { o.querySelector('.obj-img').alt = v; return; }
      if (f === 'src') { o.dataset.src = v; o.querySelector('.obj-img').src = STATIC + v; return; }
      if (f === 'blend') { o.dataset.blend = v; o.style.mixBlendMode = v || ''; return; }
      if (f === 'filter') { o.dataset.filter = v; o.style.filter = v; return; }
      if (['mask', 'loop'].includes(f)) { if (v) o.dataset[f] = v; else delete o.dataset[f]; return; }
      o.dataset[['x', 'y', 'w'].includes(f) ? key(f) : f] = v;
      place(o);
    }

    story.addEventListener('pointerdown', e => {
      const o = e.target.closest('.obj');
      if (!o || o.hasAttribute('data-cover') || !scenes[cur].contains(o)) return;
      e.preventDefault();
      select(o);
      const r = scenes[cur].querySelector('.scene-box').getBoundingClientRect();
      drag = { o, r, dx: e.clientX - (r.left + val(o, 'x') / 100 * r.width), dy: e.clientY - (r.top + val(o, 'y') / 100 * r.height) };
      o.setPointerCapture(e.pointerId);
    });
    story.addEventListener('pointermove', e => {
      if (!drag) return;
      const { o, r } = drag;
      o.dataset[key('x')] = (((e.clientX - drag.dx - r.left) / r.width) * 100).toFixed(1);
      o.dataset[key('y')] = (((e.clientY - drag.dy - r.top) / r.height) * 100).toFixed(1);
      place(o); select(o);
    });
    story.addEventListener('pointerup', () => { drag = null; });
    story.addEventListener('wheel', e => {
      if (!sel) return;
      e.preventDefault();
      const step = e.deltaY > 0 ? -1 : 1;
      if (e.shiftKey) sel.dataset.rot = ((parseFloat(sel.dataset.rot) || 0) + step * 2).toFixed(0);
      else sel.dataset[key('w')] = Math.max(1, val(sel, 'w') + step * 0.3).toFixed(1);
      place(sel); select(sel);
    }, { passive: false });

    panel.addEventListener('input', e => {
      const f = e.target.dataset.f, sc = e.target.dataset.sc;
      if (f && sel) setField(sel, f, e.target.value);
      if (sc === 'title') {
        const s = scenes[cur];
        s.dataset.title = e.target.value;
        s.querySelector('.scene-title').innerHTML = e.target.value.split('|').filter(Boolean)
          .map(l => `<span class="line"><span class="line-in">${l.trim().replace(/</g, '&lt;')}</span></span>`).join('');
      } else if (sc === 'text') scenes[cur].querySelector('.scene-text').textContent = e.target.value;
    });
    panel.addEventListener('click', e => {
      const a = e.target.dataset.se;
      if (!a) return;
      const box = scenes[cur].querySelector('.scene-box');
      if (a === 'prev') show(cur - 1);
      if (a === 'next') show(cur + 1);
      if (a === 'add') {
        const src = prompt('Plik w static/ (np. img/sceny/flaga.webp):', 'img/sceny/');
        if (!src) return;
        const o = document.createElement('div');
        o.className = 'obj';
        Object.assign(o.dataset, { src, id: '', x: 50, y: 50, w: 20, rot: 0, depth: 0.3 });
        o.innerHTML = `<div class="obj-par"><img class="obj-img" src="${STATIC + src}" alt="" draggable="false"></div>`;
        box.appendChild(o);
        place(o); select(o);
      }
      if (sel && a === 'front') box.appendChild(sel);
      if (sel && a === 'back') box.prepend(sel);
      if (sel && a === 'del' && confirm('Usunąć warstwę ze sceny?')) { sel.remove(); select(null); }
      if (a === 'save') save();
    });

    function serialize() {
      return scenes.map(s => ({
        id: s.dataset.scene, title: s.dataset.title || '', title_m: s.dataset.titleM || '', blur_m: s.dataset.blurM || '', text: s.querySelector('.scene-text').textContent.trim(), text_m: s.querySelector('.scene-text--m')?.textContent.trim() || '',
        bg: s.dataset.bg || '', intro: s.dataset.intro || '', outro: s.dataset.outro || '',
        shade: s.hasAttribute('data-shade'), stars: parseInt(s.dataset.stars, 10) || 0, cta: s.hasAttribute('data-cta'), stay: s.hasAttribute('data-stay'), kicker: s.dataset.kicker || '',
        objects: objs(s).map(o => {
          const d = o.dataset, out = { id: d.id || '', src: d.src, alt: o.querySelector('.obj-img').alt };
          if (o.hasAttribute('data-cover')) out.cover = true;
          if (o.hasAttribute('data-flip')) out.flip = true;
          ['x', 'y', 'w', 'rot', 'depth'].forEach(k => { out[k] = parseFloat(d[k]) || 0; });
          ['role', 'blend', 'mask', 'loop', 'filter', 'offer', 'proj'].forEach(k => { if (d[k]) out[k] = d[k]; });
          ['mx', 'my', 'mw'].forEach(k => { if (d[k] !== undefined && d[k] !== '') out[k] = parseFloat(d[k]); });
          if (out.proj) { out.project = out.proj; delete out.proj; }
          const spots = [...o.querySelectorAll('.hotspot:not(.hotspot--offer)')];
          if (spots.length) out.hotspots = spots.map(h => {
            const card = h.querySelector('.hotspot-card'), txt = sel => {
              const el = card.querySelector(sel); if (!el) return '';
              const lab = el.querySelector('i'); return el.textContent.slice(lab ? lab.textContent.length : 0).trim();
            };
            const spot = { x: parseFloat(h.dataset.hx), y: parseFloat(h.dataset.hy),
                           title: card.querySelector('strong').textContent, text: txt('.hs-site') };
            if (txt('.hs-part')) spot.part = txt('.hs-part');
            if (txt('.hs-rocket')) spot.rocket = txt('.hs-rocket');
            if (txt('.hs-plus')) spot.plus = txt('.hs-plus');
            return spot;
          });
          return out;
        }),
      }));
    }
    async function save() {
      const token = (document.cookie.match(/csrftoken=([^;]+)/) || [])[1] || '';
      status('Zapisuję…');
      try {
        const r = await fetch(story.dataset.saveUrl, {
          method: 'POST', headers: { 'Content-Type': 'application/json', 'X-CSRFToken': token },
          body: JSON.stringify({ scenes: serialize() }),
        });
        const j = await r.json();
        status(j.ok ? `Zapisano ${j.count} scen do core/scenes.json ✓` : 'Błąd: ' + j.error);
      } catch (err) { status('Błąd zapisu: ' + err.message); }
    }
    addEventListener('resize', fillScene);
    show(0);
  }
})();
