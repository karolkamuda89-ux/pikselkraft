/* /wycena/ – lejek (karty otwiera static/js/tiles.js): ktore kafelki otwarto, czy klient doszedl
   do formularza, zaczal go wypelniac, kliknal telefon. Zdarzenia ida do /wycena/e/ (views.price_guide_event).
   Bez cookies: identyfikator wizyty jest losowany przy kazdym wczytaniu strony i trzymany tylko w pamieci. */
(() => {
  const grid = document.querySelector('[data-grid]');
  if (!grid) return;
  const form = document.querySelector('[data-form]');
  const floatBtn = document.querySelector('[data-float]');
  const started = Date.now();
  const vid = (crypto.randomUUID ? crypto.randomUUID() : Date.now().toString(16) + Math.random().toString(16).slice(2)).slice(0, 40);
  let opened = 0;

  // ---------- zdarzenia ----------
  const send = (e, extra = {}) => {
    const body = JSON.stringify({ v: vid, e, ...extra });
    try {
      if (!navigator.sendBeacon || !navigator.sendBeacon('/wycena/e/', new Blob([body], { type: 'application/json' }))) {
        fetch('/wycena/e/', { method: 'POST', body, keepalive: true, headers: { 'Content-Type': 'application/json' } });
      }
    } catch { /* licznik nie moze psuc strony */ }
  };

  // skad przyszedl (ten sam format co ukryte pole "source" na stronie glownej – core/source.py)
  const q = new URLSearchParams(location.search);
  const src = new URLSearchParams();
  let refHost = '';
  try { refHost = document.referrer ? new URL(document.referrer).hostname : ''; } catch { /* zly adres */ }
  if (refHost && refHost !== location.hostname) src.set('ref', refHost);
  ['utm_source', 'utm_medium', 'utm_campaign', 'utm_term', 'utm_content'].forEach(k => { if (q.get(k)) src.set(k, q.get(k).slice(0, 100)); });
  ['gclid', 'gbraid', 'wbraid', 'fbclid'].forEach(k => { if (q.has(k)) src.set(k, '1'); });
  if (refHost === location.hostname && ![...src.keys()].length) src.set('internal', '1');
  src.set('landing', location.pathname);
  const srcValue = src.toString();
  document.querySelectorAll('[data-source]').forEach(i => { i.value = srcValue; });
  document.querySelectorAll('[data-visit]').forEach(i => { i.value = vid; });

  // po wyslaniu formularza (komunikat po przeladowaniu) nie liczymy drugiej wizyty
  if (!document.querySelector('.form-success')) {
    send('view', { src: srcValue, d: matchMedia('(max-width: 759px)').matches ? 'm' : 'd' });
  }

  // ---------- kafelki: otwieranie robi tiles.js, tu tylko liczymy ----------
  document.addEventListener('tile:open', e => {
    opened += 1;
    send('open', { t: e.detail });
    if (opened >= 2) floatBtn && floatBtn.classList.add('on');
  });

  // ---------- formularz, telefon, plywajacy przycisk ----------
  const author = document.querySelector('[data-author]');
  if (author && 'IntersectionObserver' in window) {
    let seen = false;
    new IntersectionObserver((entries, obs) => {
      if (!seen && entries.some(en => en.isIntersecting)) {
        seen = true; send('author'); obs.disconnect();
        floatBtn && floatBtn.classList.remove('on');
      }
    }, { threshold: 0.35 }).observe(author);
  }
  if (form) {
    let startedForm = false;
    form.addEventListener('input', () => { if (!startedForm) { startedForm = true; send('fstart'); } });
  }
  document.addEventListener('click', e => {
    if (e.target.closest('a[href^="tel:"]')) send('phone');
    const cta = e.target.closest('[data-cta]');
    if (cta) send('cta', { t: Number(cta.dataset.cta) });
  });
  addEventListener('scroll', () => {
    if (!floatBtn) return;
    const half = scrollY > (document.documentElement.scrollHeight - innerHeight) * 0.5;
    const nearForm = author && author.getBoundingClientRect().top < innerHeight;
    if (half && !nearForm) floatBtn.classList.add('on');
    if (nearForm) floatBtn.classList.remove('on');
  }, { passive: true });

  // czas na stronie: przy wyjsciu albo schowaniu karty
  addEventListener('visibilitychange', () => {
    if (document.visibilityState === 'hidden') send('leave', { s: Math.round((Date.now() - started) / 1000) });
  });
})();
