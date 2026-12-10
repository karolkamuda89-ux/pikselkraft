/* Karty-rozdzialy (poradnik /wycena/ i wpisy bloga): klik lub Enter otwiera karte (otwarta jest jedna naraz),
   "Dalej" otwiera nastepna, "Zamknij" zamyka. Na telefonie po otwarciu ekran przewija sie do poczatku karty.
   Kazde otwarcie wysyla zdarzenie "tile:open" (detail = numer karty) – nasluchuje go licznik lejka w wycena.js. */
(() => {
  const grid = document.querySelector('[data-grid]');
  if (!grid) return;
  const tiles = [...grid.querySelectorAll('[data-tile]')].filter(t => !t.classList.contains('is-feature'));
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const narrow = () => matchMedia('(max-width: 759px)').matches;

  const setOpen = (tile, open) => {
    tile.classList.toggle('is-open', open);
    tile.querySelector('.k-head').setAttribute('aria-expanded', String(open));
    tile.querySelector('.k-body').hidden = !open;
  };
  const openTile = (tile, scroll) => {
    tiles.forEach(t => { if (t !== tile && t.classList.contains('is-open')) setOpen(t, false); });
    setOpen(tile, true);
    document.dispatchEvent(new CustomEvent('tile:open', { detail: Number(tile.dataset.tile) }));
    if (scroll) {
      // po przestawieniu siatki: poczatek karty pod naglowkiem strony
      setTimeout(() => tile.scrollIntoView({ behavior: reduce ? 'auto' : 'smooth', block: 'start' }), reduce ? 0 : 180);
    }
  };
  const toggle = tile => {
    if (tile.classList.contains('is-open')) setOpen(tile, false);
    else openTile(tile, narrow());
  };

  tiles.forEach(tile => {
    const head = tile.querySelector('.k-head');
    if (!head) return;
    head.addEventListener('click', () => toggle(tile));
    head.addEventListener('keydown', e => {
      if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); toggle(tile); }
    });
    const close = tile.querySelector('[data-close]');
    close && close.addEventListener('click', () => { setOpen(tile, false); head.focus({ preventScroll: true }); });
  });
  grid.addEventListener('click', e => {
    const next = e.target.closest('[data-next]');
    if (!next) return;
    const tile = tiles.find(t => t.dataset.tile === next.dataset.next);
    if (tile) openTile(tile, true);
  });
})();
