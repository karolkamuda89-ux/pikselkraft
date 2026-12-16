/* "O mnie" jako czat (templates/core/_chat.html). Tresc jest w HTML od razu, skrypt tylko ja odslania:
   1. po przewinieciu do czatu pokazuje wstep wiadomosc po wiadomosci (z "..." pisania przed odpowiedzia),
   2. klik w pytanie przenosi jego grupe na koniec rozmowy i odslania ja tak samo; przycisk pytania znika.
   Przy "ograniczonym ruchu" wszystko pojawia sie od razu. Bez JS widac cala rozmowe. */
(() => {
  const chat = document.querySelector('[data-chat]');
  if (!chat) return;
  const thread = chat.querySelector('[data-chat-thread]');
  const typing = chat.querySelector('[data-chat-typing]');
  const options = chat.querySelector('[data-chat-options]');
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const wait = ms => new Promise(r => setTimeout(r, reduce ? 0 : ms));
  let busy = false;

  // od teraz rozmowa jest "zywa": grupy i wiadomosci ukryte do czasu odslonienia
  chat.classList.add('is-live');
  options.classList.add('is-waiting');   // pytania aktywne dopiero po wstepie
  thread.querySelectorAll('.msg').forEach(m => { if (m !== typing) m.classList.add('is-pending'); });

  // nowa wiadomosc: przewin okno czatu do dolu (okno ma stala wysokosc, strona sie nie rusza)
  const keepInView = () => {
    thread.scrollTo({ top: thread.scrollHeight, behavior: reduce ? 'auto' : 'smooth' });
  };

  const reveal = async group => {
    busy = true;
    options.classList.add('is-waiting');
    group.classList.add('is-shown');
    thread.appendChild(group);
    thread.appendChild(typing);   // "..." zawsze na koncu
    for (const msg of group.querySelectorAll('.msg')) {
      if (msg.classList.contains('msg-me')) {
        typing.hidden = false;
        keepInView(typing);
        await wait(Math.min(1400, 450 + msg.textContent.length * 9));   // dluzsza wiadomosc = dluzsze pisanie
        typing.hidden = true;
      } else {
        await wait(250);
      }
      if (msg.hasAttribute('data-typewrite') && !reduce) {
        // pytanie odwiedzajacego wypisuje sie litera po literze
        const text = msg.textContent;
        msg.textContent = '';
        msg.classList.remove('is-pending');
        msg.classList.add('is-typing');
        for (let i = 1; i <= text.length; i++) {
          msg.textContent = text.slice(0, i);
          await wait(text[i - 1] === ' ' ? 40 : 65);
        }
        msg.classList.remove('is-typing');
        await wait(350);
        continue;
      }
      msg.classList.remove('is-pending');
      keepInView(msg);
      await wait(180);
    }
    options.classList.remove('is-waiting');
    busy = false;
  };

  // wstep: gdy czat pojawi sie na ekranie
  const start = thread.querySelector('[data-group="start"]');
  const startChat = () => reveal(start);
  if (location.hash === '#o-mnie' || reduce || !('IntersectionObserver' in window)) {
    startChat();
  } else {
    const io = new IntersectionObserver(entries => {
      if (entries.some(e => e.isIntersecting)) { io.disconnect(); startChat(); }
    }, { threshold: 0.35 });
    io.observe(chat);
  }

  // "O mnie" w menu: jesli czat jest na tej stronie, przewin do niego (zamiast przeladowania strony glownej)
  document.querySelectorAll('a[href$="#o-mnie"]').forEach(a => a.addEventListener('click', e => {
    e.preventDefault();
    document.body.classList.remove('nav-open');
    const headerH = parseFloat(getComputedStyle(document.documentElement).getPropertyValue('--header-h')) || 68;
    const top = chat.getBoundingClientRect().top + scrollY - headerH - (innerWidth < 860 ? 12 : 20);
    if (window.pkLenis) window.pkLenis.scrollTo(top, { immediate: reduce });
    else window.scrollTo({ top, behavior: reduce ? 'auto' : 'smooth' });
    history.replaceState(null, '', '#o-mnie');
  }));

  options.addEventListener('click', e => {
    const btn = e.target.closest('[data-ask]');
    if (!btn || busy) return;
    const group = thread.querySelector(`[data-group="${btn.dataset.ask}"]`);
    btn.remove();
    if (!options.querySelector('[data-ask]')) options.classList.add('is-done');
    if (group) reveal(group);
  });
})();
