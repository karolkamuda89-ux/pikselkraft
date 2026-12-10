/* =========================================================================
   Pikselkraft – skrypty strony (poza historia ze scenami, ktora jest w story.js):
     1. menu na telefonie i tlo naglowka po przewinieciu,
     2. plynne przewijanie (Lenis) zsynchronizowane z GSAP ScrollTrigger,
     3. animacje wejscia sekcji, pikselowe przejscia, makiety obracane w 3D,
     4. suwak "przed / po",
     5. kalkulator wyceny -> formularz kontaktowy.
   GSAP i Lenis laduja sie z CDN; gdy ich nie ma (blad sieci) lub uzytkownik
   wybral ograniczony ruch – strona dziala bez animacji.
   ========================================================================= */
(() => {
  const reduceMotion = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const header = document.querySelector('.site-header');
  const headerH = () => (header ? header.offsetHeight : 0);

  // ---------- 1. menu i naglowek ----------
  const toggle = document.querySelector('.nav-toggle');
  const setNav = open => {
    document.body.classList.toggle('nav-open', open);
    toggle && toggle.setAttribute('aria-expanded', String(open));
  };
  toggle && toggle.addEventListener('click', () => setNav(!document.body.classList.contains('nav-open')));
  const onScrollHeader = () => header && header.classList.toggle('scrolled', scrollY > 40);
  addEventListener('scroll', onScrollHeader, { passive: true });
  onScrollHeader();

  // ---------- 2. plynne przewijanie ----------
  let lenis = null;
  if (!reduceMotion && window.Lenis) {
    lenis = new window.Lenis({ lerp: 0.11 });
    window.pkLenis = lenis;   // historia (story.js) przewija nim plynnie do oferty po ostatniej scenie
    if (window.gsap && window.ScrollTrigger) {
      lenis.on('scroll', window.ScrollTrigger.update);
      window.gsap.ticker.add(t => lenis.raf(t * 1000));
      window.gsap.ticker.lagSmoothing(0);
    } else {
      const raf = t => { lenis.raf(t); requestAnimationFrame(raf); };
      requestAnimationFrame(raf);
    }
  }

  // linki do sekcji na tej samej stronie (#kontakt itd.) – plynnie i z odstepem na naglowek
  document.addEventListener('click', e => {
    const a = e.target.closest('a[href*="#"]');
    if (!a || a.pathname !== location.pathname) return;
    const target = a.hash.length > 1 && document.querySelector(a.hash);
    if (!target) return;
    e.preventDefault();
    setNav(false);
    if (lenis) lenis.scrollTo(target, { offset: -headerH() });
    else target.scrollIntoView({ behavior: reduceMotion ? 'auto' : 'smooth' });
    history.replaceState(null, '', a.hash);
  });

  // ---------- 3. animacje przy przewijaniu ----------
  const gsap = window.gsap, ST = window.ScrollTrigger;
  // pikselowe przejscia: na kazdym pasku jeden canvas z kwadracikami, ktore znikaja w losowej kolejnosci
  // przy przewijaniu. Wczesniej byly to tysiace elementow <span> animowanych przez GSAP – to zacinalo strone.
  initPixelDividers();

  if (gsap && ST && !reduceMotion) {
    gsap.registerPlugin(ST);

    gsap.utils.toArray('.reveal').forEach(el => {
      gsap.from(el, {
        y: 28, opacity: 0, duration: 0.8, ease: 'power3.out',
        scrollTrigger: { trigger: el, start: 'top 88%', once: true },
      });
    });

    // makiety urzadzen: lekki obrot w 3D zalezny od pozycji na ekranie
    gsap.utils.toArray('[data-tilt]').forEach(el => {
      // delikatnie: mocniejszy obrot znieksztalca zrzut i utrudnia czytanie
      gsap.fromTo(el, { rotateX: 7, rotateY: -6, y: 24 }, {
        rotateX: -3, rotateY: 4, y: -8, ease: 'none',
        scrollTrigger: { trigger: el, start: 'top bottom', end: 'bottom top', scrub: true },
      });
    });
  }

  // ---------- 4. suwak przed / po ----------
  document.querySelectorAll('[data-before-after]').forEach(box => {
    const range = box.querySelector('.ba-range');
    const set = () => box.style.setProperty('--pos', range.value + '%');
    range.addEventListener('input', set);
    set();
  });

  // ---------- 5. kalkulator wyceny (sekcja Wycena i wysuwany panel w historii) ----------
  const dataEl = document.getElementById('pricing-data');
  const calcs = [...document.querySelectorAll('[data-calc]')];
  if (calcs.length && dataEl) {
    const pricing = JSON.parse(dataEl.textContent);
    calcs.forEach(calc => {
      const totalEl = calc.querySelector('[data-calc-total]');
      const boxes = [...calc.querySelectorAll('[data-calc-addon]')];
      const note = calc.querySelector('[data-calc-note]');
      const current = () => pricing.base.find(b => b.id === (calc.querySelector('[data-calc-base]:checked') || {}).value);

      const read = () => {
        const base = current();
        const addonIds = boxes.filter(b => b.checked).map(b => b.value);
        const addons = pricing.addons.filter(a => addonIds.includes(a.id));
        const total = base && base.price != null ? base.price + addons.reduce((s, a) => s + a.price, 0) : null;
        const text = total == null ? 'wycena indywidualna' : `od ${total.toLocaleString('pl-PL')} zł`;
        return { base, addonIds, addons, text };
      };

      // narzedzia bez limitu w kazdym pakiecie; podpowiedz mowi tylko, ile wybrano
      const limitTools = () => {
        const base = current();
        const picked = boxes.filter(b => b.checked).length;
        note.textContent = base && base.price == null
          ? `Zaznacz, czego potrzebujesz (wybrano ${picked}). W projekcie indywidualnym uwzględnię to w wycenie po rozmowie.`
          : `Zaznacz dowolne narzędzia, bez limitu (wybrano ${picked}).`;
      };

      // trzy kroki: 1) pakiet, 2) narzedzia, 3) dane kontaktowe (krotki formularz wysylany w tle)
      const nextBtn = calc.querySelector('[data-calc-next]');
      const submitBtn = calc.querySelector('[data-calc-submit]');
      const picked = calc.querySelector('[data-calc-picked]');
      const form = calc.querySelector('[data-calc-form]');
      // tryb z kafelkami (oferta w historii): krok 1 to kafelki pakietow, kalkulator zaczyna od kroku 2
      const tiles = calc.hasAttribute('data-calc-tiles');
      let step = tiles ? 2 : 1;
      const setStep = n => {
        if (tiles && n === 1) { calc.dispatchEvent(new CustomEvent('calc:back', { bubbles: true })); return; }
        step = Math.min(3, Math.max(tiles ? 2 : 1, n || 1));
        if (!current()) step = tiles ? 2 : 1;
        calc.dataset.step = step;
        calc.querySelectorAll('.calc-steps [data-calc-goto]').forEach(b => {
          if (+b.dataset.calcGoto === step) b.setAttribute('aria-current', 'step'); else b.removeAttribute('aria-current');
        });
        update();
        const scroller = calc.closest('[data-offer-drawer]');
        if (scroller) scroller.scrollTop = 0;
        if (step === 3) setTimeout(() => calc.querySelector('[data-calc-form] input[name="phone"]')?.focus({ preventScroll: true }), 350);
      };

      const update = () => {
        limitTools();
        const { base, text } = read();
        if (totalEl.textContent !== text) {
          totalEl.textContent = text;
          totalEl.classList.remove('bump'); void totalEl.offsetWidth; totalEl.classList.add('bump');
        }
        nextBtn.hidden = step === 3;
        submitBtn.hidden = step !== 3 || calc.classList.contains('is-sent');
        calc.dataset.tools = '1';
        calc.dataset.pkg = base ? base.id : '';
        picked.textContent = base ? base.label : '';
      };
      calc.addEventListener('change', update);
      nextBtn.addEventListener('click', () => setStep(step + 1));
      calc.querySelectorAll('[data-calc-goto]').forEach(b => b.addEventListener('click', () => setStep(+b.dataset.calcGoto)));
      calc.addEventListener('calc:step', e => setStep(e.detail));   // story.js: otwarcie na wybranym kroku
      update();

      // krok 3: wysylka w tle – pakiet, narzedzia i wlasne narzedzie jada razem z danymi (kwote liczy serwer)
      const formError = calc.querySelector('[data-calc-form-error]');
      form.addEventListener('submit', async e => {
        e.preventDefault();
        const { base, addonIds } = read();
        if (!base) return;
        form.querySelector('[data-calc-form-base]').value = base.id;
        form.querySelector('[data-calc-form-addons]').value = addonIds.join(',');
        const data = new FormData(form);
        const wish = (calc.querySelector('[data-calc-custom]') || {}).value?.trim();
        if (wish) data.set('message', ((data.get('message') || '').trim() + '\n\nPotrzebuję też: ' + wish).trim());
        form.querySelectorAll('.has-error').forEach(f => f.classList.remove('has-error'));
        form.querySelectorAll('.field-error').forEach(el => el.remove());
        formError.hidden = true;
        submitBtn.disabled = true;
        try {
          const res = await fetch(form.action, { method: 'POST', body: data, headers: { 'X-Requested-With': 'fetch' } });
          const out = await res.json();
          if (out.ok) {
            calc.classList.add('is-sent');
            form.hidden = true;
            calc.querySelector('[data-calc-thanks]').hidden = false;
            if (window.pkConversion) window.pkConversion('form');   // Google Ads (static/js/consent.js)
            update();
            return;
          }
          // bledy pol pod polami, ogolne (np. limit wysylek) pod formularzem
          Object.entries(out.errors || {}).forEach(([name, msgs]) => {
            const field = form.querySelector(`[data-field="${name}"]`);
            if (field) {
              field.classList.add('has-error');
              const span = document.createElement('span'); span.className = 'field-error'; span.textContent = msgs.join(' ');
              field.appendChild(span);
            } else { formError.textContent = msgs.join(' '); formError.hidden = false; }
          });
        } catch {
          formError.textContent = 'Nie udało się wysłać. Sprawdź połączenie albo zadzwoń.';
          formError.hidden = false;
        } finally {
          submitBtn.disabled = false;
        }
      });
    });
  }

  // ---------- 5. skad przyszedl klient (ukryte pole "source" w formularzach -> panel admina, core/source.py) ----------
  // Bez cookies: zrodlo z biezacej wizyty (domena strony, z ktorej ktos przyszedl, i parametry kampanii, np. z reklamy).
  // Miedzy podstronami pamietane w sessionStorage (do zamkniecia karty) tylko po zgodzie na cookies.
  // Musi byc przed 5a: tam z adresu znika ?wybor=…
  (() => {
    const inputs = document.querySelectorAll('[data-source]');   // formularze sa na stronie glownej; zrodlo zapamietujemy na kazdej podstronie
    const KEY = 'pk-source';
    const q = new URLSearchParams(location.search);
    const now = new URLSearchParams();
    let refHost = '';
    try { refHost = document.referrer ? new URL(document.referrer).hostname : ''; } catch { /* niepoprawny adres */ }
    if (refHost && refHost !== location.hostname) now.set('ref', refHost);
    ['utm_source', 'utm_medium', 'utm_campaign', 'utm_term', 'utm_content'].forEach(k => { if (q.get(k)) now.set(k, q.get(k).slice(0, 100)); });
    ['gclid', 'gbraid', 'wbraid', 'fbclid'].forEach(k => { if (q.has(k)) now.set(k, '1'); });
    let consent = null, saved = null;
    try { consent = localStorage.getItem('pk-consent'); saved = sessionStorage.getItem(KEY); } catch { /* tryb prywatny */ }
    let value;
    if ([...now.keys()].length) {
      now.set('landing', location.pathname);
      value = now.toString();
      if (consent === 'granted') { try { sessionStorage.setItem(KEY, value); } catch { /* brak miejsca */ } }
    } else if (consent === 'granted' && saved) {
      value = saved;
    } else {
      value = refHost === location.hostname ? 'internal=1' : 'landing=' + encodeURIComponent(location.pathname);
    }
    inputs.forEach(i => { i.value = value; });
  })();

  // ---------- 5a. klik w pakiet / usluge / opieke -> dopisek w wiadomosci formularza kontaktowego ----------
  // data-pick + data-pick-label (np. "Strona firmowa", "Audyt SEO i wizytówka Google", "pakiet Opieka").
  // Z podstron link prowadzi na /?wybor=…#kontakt – wtedy dopisek dodajemy po wczytaniu strony glownej.
  const msgField = document.getElementById('id_message');
  if (msgField) {
    const pick = label => {
      if (label && !msgField.value.includes(label)) msgField.value = (msgField.value.trim() ? msgField.value.trim() + '\n' : '') + `Interesuje mnie: ${label}.`;
    };
    document.addEventListener('click', e => {
      const a = e.target.closest('[data-pick]');
      if (a) pick(a.dataset.pickLabel);
    });
    const wanted = new URLSearchParams(location.search).get('wybor');
    if (wanted) {
      const src = document.querySelector(`[data-pick="${CSS.escape(wanted)}"]`);
      pick(src && src.dataset.pickLabel);
      history.replaceState(null, '', location.pathname + location.hash);
    }
  }

  // ---------- 5b. hosting i opieka: okres rozliczenia zmienia widoczne ceny ----------
  document.querySelectorAll('[data-care]').forEach(box => {
    const buttons = box.querySelectorAll('[data-care-period]');
    buttons.forEach(b => b.addEventListener('click', () => {
      buttons.forEach(x => x.setAttribute('aria-pressed', String(x === b)));
      box.querySelectorAll('[data-care-price]').forEach(p => { p.hidden = p.dataset.carePrice !== b.dataset.carePeriod; });
    }));
  });

  // ---------- 6. podglad calego projektu ----------
  const dialog = document.getElementById('project-dialog');
  const projectsEl = document.getElementById('projects-data');
  if (dialog && projectsEl && dialog.showModal) {
    const projects = JSON.parse(projectsEl.textContent);
    const $ = sel => dialog.querySelector(sel);
    const frame = $('[data-pd-frame]'), shots = $('[data-pd-shots]'), body = $('.pd-body');
    const tabs = [...dialog.querySelectorAll('[data-pd-view]')];
    let current = null, opener = null;

    const showView = view => {
      const parts = current.views[view] || [];
      tabs.forEach(t => t.setAttribute('aria-pressed', String(t.dataset.pdView === view)));
      frame.classList.toggle('is-mobile', view === 'mobile');
      // telefon: zrzut w 2x, wyswietlany w polowie szerokosci; pierwsze dwa kawalki od razu, reszta leniwie
      shots.innerHTML = parts.map((p, i) =>
        `<img src="${p.src}" width="${view === 'mobile' ? p.w / 2 : p.w}" height="${view === 'mobile' ? p.h / 2 : p.h}"` +
        ` alt="${i ? '' : 'Pełny zrzut strony ' + current.name}" loading="${i < 2 ? 'eager' : 'lazy'}" decoding="async">`).join('');
      body.scrollTop = 0;
    };

    const open = (slug, trigger) => {
      current = projects[slug];
      if (!current) return;
      opener = trigger;
      $('[data-pd-name]').textContent = current.name;
      $('[data-pd-summary]').textContent = current.summary;
      const link = $('[data-pd-url]');
      link.hidden = !current.url;
      if (current.url) link.href = current.url;
      $('[data-pd-host]').textContent = current.url ? current.url.replace(/^https?:\/\//, '').replace(/\/$/, '') : current.name;
      // na telefonie od razu widok telefonu
      showView(innerWidth < 700 ? 'mobile' : 'desktop');
      if (lenis) lenis.stop();
      dialog.showModal();
    };

    document.addEventListener('click', e => {
      const t = e.target.closest('[data-project]');
      if (t) open(t.dataset.project, t);
    });
    tabs.forEach(t => t.addEventListener('click', () => showView(t.dataset.pdView)));
    $('[data-pd-close]').addEventListener('click', () => dialog.close());
    // klikniecie w przyciemnione tlo zamyka okno
    dialog.addEventListener('click', e => { if (e.target === dialog) dialog.close(); });
    dialog.addEventListener('close', () => {
      if (lenis) lenis.start();
      shots.innerHTML = '';
      opener && opener.focus && opener.focus({ preventScroll: true });
    });
  }

  // ---------- pikselowe przejscia (canvas) ----------
  function initPixelDividers() {
    const CELL = 12, ROWS = 4;
    const bars = [...document.querySelectorAll('.px-divider')].map(div => {
      const canvas = document.createElement('canvas');
      div.appendChild(canvas);
      return { div, canvas, ctx: canvas.getContext('2d'), seeds: null, cols: 0, last: -1 };
    });
    if (!bars.length) return;

    const layout = () => {
      const dpr = Math.min(devicePixelRatio || 1, 2);
      bars.forEach(b => {
        const w = b.div.clientWidth, h = CELL * ROWS;
        b.canvas.width = Math.round(w * dpr); b.canvas.height = Math.round(h * dpr);
        b.ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
        b.cols = Math.ceil(w / CELL);
        // kazdy kwadracik dostaje losowy "moment znikniecia" (0–0.8 postepu)
        b.seeds = Float32Array.from({ length: b.cols * ROWS }, () => Math.random() * 0.8);
        b.color = getComputedStyle(b.div).color;
        b.last = -1;
      });
    };

    const draw = (b, p) => {
      const { ctx, cols, seeds } = b;
      ctx.clearRect(0, 0, cols * CELL, ROWS * CELL);
      ctx.fillStyle = b.color;
      for (let i = 0; i < seeds.length; i++) {
        const k = Math.min(1, Math.max(0, (p - seeds[i]) / 0.2));   // 0 = caly kwadrat, 1 = zniknal
        if (k >= 1) continue;
        const size = CELL * (1 - k), off = (CELL - size) / 2;
        ctx.fillRect((i % cols) * CELL + off, ((i / cols) | 0) * CELL + off, size, size);
      }
    };

    // postep jak wczesniej w ScrollTrigger: od "gora paska na 95% ekranu" do "na 45% ekranu".
    // Liczony dla wszystkich pasek (6 pomiarow – tanio), przerysowany tylko przy zmianie: paski poza ekranem
    // maja staly postep 0 albo 1, wiec nie kosztuja nic, a po skoku linkiem do sekcji nie zostaja "pelne".
    let queued = false;
    const update = () => {
      queued = false;
      const vh = innerHeight;
      bars.forEach(b => {
        const top = b.div.getBoundingClientRect().top;
        let p = reduceMotion ? 0 : Math.min(1, Math.max(0, (vh * 0.95 - top) / (vh * 0.5)));
        p = Math.round(p * 200) / 200;   // przerysuj tylko przy realnej zmianie
        if (p !== b.last) { b.last = p; draw(b, p); }
      });
    };
    const queue = () => { if (!queued) { queued = true; requestAnimationFrame(update); } };

    let rt;
    addEventListener('resize', () => { clearTimeout(rt); rt = setTimeout(() => { layout(); queue(); }, 150); });
    if (!reduceMotion) addEventListener('scroll', queue, { passive: true });
    layout();
    update();
  }
})();
