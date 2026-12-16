/* Strona glowna – pomiar (model HomeVisit, panel: "Lejek strony głównej"): do ktorej sceny intro ktos doszedl,
   czy kliknal "Pomin intro", czy otworzyl oferte albo wycene w intro, czy dotarl do czatu i o co w nim pytal,
   czy doszedl do formularza. Skrypt tylko patrzy na strone (story.js i chat.js nic o nim nie wiedza).
   Bez cookies: identyfikator wizyty jest losowany przy kazdym wczytaniu strony i trzymany tylko w pamieci. */
(() => {
  const story = document.getElementById('historia');
  if (!story) return;
  const started = Date.now();
  const vid = (crypto.randomUUID ? crypto.randomUUID() : Date.now().toString(16) + Math.random().toString(16).slice(2)).slice(0, 40);
  const once = new Set();

  const send = (e, extra = {}) => {
    const body = JSON.stringify({ v: vid, e, ...extra });
    try {
      if (!navigator.sendBeacon || !navigator.sendBeacon('/e/', new Blob([body], { type: 'application/json' }))) {
        fetch('/e/', { method: 'POST', body, keepalive: true, headers: { 'Content-Type': 'application/json' } });
      }
    } catch { /* licznik nie moze psuc strony */ }
  };
  const sendOnce = (e, extra) => { if (!once.has(e)) { once.add(e); send(e, extra); } };

  // skad przyszedl: to samo, co main.js wpisuje do ukrytego pola "source" formularza (main.js laduje sie wczesniej)
  const srcInput = document.querySelector('[data-source]');
  const src = srcInput && srcInput.value ? srcInput.value : 'landing=' + encodeURIComponent(location.pathname);
  // id wizyty jedzie z formularzem kontaktowym i z kalkulatorem: serwer zaznaczy, ze ta wizyta wyslala wiadomosc
  document.querySelectorAll('[data-visit]').forEach(i => { i.value = vid; });

  // po wyslaniu formularza (komunikat po przeladowaniu) nie liczymy drugiej wizyty
  if (document.querySelector('.form-success')) return;
  send('view', { src, d: matchMedia('(max-width: 759px)').matches ? 'm' : 'd' });

  // ---------- intro: najdalsza scena, "Pomin intro", oferta i wycena ----------
  const scenes = [...story.querySelectorAll('.scene')];
  const sceneNow = () => scenes.findIndex(s => s.classList.contains('is-active')) + 1;
  let maxScene = 1;
  const offerDrawer = story.querySelector('[data-planet-drawer]');
  const calcHost = story.querySelector('[data-offer-drawer]');
  new MutationObserver(() => {
    const n = sceneNow();
    if (n > maxScene) { maxScene = n; send('scene', { n }); }
    if (offerDrawer && offerDrawer.classList.contains('is-open')) sendOnce('offer');
    if (calcHost && calcHost.closest('.drawer-open')) sendOnce('calc');
  }).observe(story, { subtree: true, attributes: true, attributeFilter: ['class'] });

  const skipBtn = story.querySelector('.story-skip');
  if (skipBtn) skipBtn.addEventListener('click', () => sendOnce('skip', { n: sceneNow() }));

  // ---------- czat, formularz, telefon ----------
  const seen = (el, e) => {
    if (!el || !('IntersectionObserver' in window)) return;
    new IntersectionObserver((entries, obs) => {
      if (entries.some(en => en.isIntersecting)) { sendOnce(e); obs.disconnect(); }
    }, { threshold: 0.35 }).observe(el);
  };
  seen(document.querySelector('[data-chat]'), 'chat');
  const form = document.querySelector('.contact-form');
  seen(form, 'contact');
  if (form) form.addEventListener('input', () => sendOnce('fstart'), { once: true });

  document.addEventListener('click', e => {
    const ask = e.target.closest('[data-ask]');
    if (ask) send('ask', { k: ask.dataset.ask });
    if (e.target.closest('.chat-opt-cta')) sendOnce('chatcta');
    if (e.target.closest('a[href^="tel:"]')) send('phone');
  });

  // czas na stronie: przy wyjsciu albo schowaniu karty
  addEventListener('visibilitychange', () => {
    if (document.visibilityState === 'hidden') send('leave', { s: Math.round((Date.now() - started) / 1000) });
  });
})();
