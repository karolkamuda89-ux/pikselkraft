/* Zgoda na cookies i tag Google (Google Ads, Consent Mode v2).
   Bez zgody tag sie nie laduje (nic nie idzie do Google). Wybor jest zapamietany w przegladarce (localStorage).
   window.pkConversion('form' | 'phone') – zliczenie konwersji, gdy jest zgoda i ustawiony send_to w settings.py. */
(() => {
  const cfg = JSON.parse(document.getElementById('google-tag').textContent);
  const bar = document.querySelector('[data-cookie-bar]');
  const KEY = 'pk-consent';
  const read = () => { try { return localStorage.getItem(KEY); } catch { return null; } };
  const save = v => { try { localStorage.setItem(KEY, v); } catch { /* tryb prywatny – zapyta znowu */ } };

  window.dataLayer = window.dataLayer || [];
  function gtag() { dataLayer.push(arguments); }
  gtag('consent', 'default', { ad_storage: 'denied', ad_user_data: 'denied', ad_personalization: 'denied', analytics_storage: 'denied' });

  let loaded = false;
  const load = () => {
    if (loaded) return;
    loaded = true;
    gtag('consent', 'update', { ad_storage: 'granted', ad_user_data: 'granted', ad_personalization: 'granted', analytics_storage: 'granted' });
    gtag('js', new Date());
    gtag('config', cfg.id);
    const s = document.createElement('script');
    s.async = true;
    s.src = 'https://www.googletagmanager.com/gtag/js?id=' + encodeURIComponent(cfg.id);
    document.head.appendChild(s);
  };

  window.pkConversion = kind => {
    if (loaded && cfg[kind]) gtag('event', 'conversion', { send_to: cfg[kind] });
  };

  const choose = v => {
    save(v);
    bar.hidden = true;
    if (v === 'granted') load();
    else if (loaded) location.reload();   // wycofanie zgody: przeladowanie strony bez tagu
  };
  bar.querySelectorAll('[data-consent]').forEach(b => b.addEventListener('click', () => choose(b.dataset.consent)));
  document.querySelectorAll('[data-cookie-open]').forEach(b => b.addEventListener('click', () => { bar.hidden = false; }));

  const state = read();
  if (state === 'granted') load();
  else if (state !== 'denied') bar.hidden = false;

  // konwersje: klikniecie w numer telefonu i wyslany formularz kontaktowy (komunikat po przeladowaniu strony)
  document.addEventListener('click', e => { if (e.target.closest('a[href^="tel:"]')) window.pkConversion('phone'); });
  if (document.querySelector('.form-success')) window.pkConversion('form');
})();
