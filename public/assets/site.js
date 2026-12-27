// Small replacement for the behaviour Wix's own scripts provided.
(() => {
  // 1. Fade-in: the page CSS keeps an element hidden until data-motion-enter="done".
  const animated = [...document.querySelectorAll('#site-root *')].filter((el) => {
    const n = getComputedStyle(el).animationName;
    return n && n.startsWith('motion-');
  });
  const show = (el) => { el.dataset.motionEnter = 'done'; el.style.animation = ''; };
  const io = new IntersectionObserver((entries) => {
    entries.forEach((e) => {
      if (!e.isIntersecting) return;
      e.target.__motion.forEach((el) => {
        el.style.animationPlayState = 'running';
        el.addEventListener('animationend', () => show(el), { once: true });
      });
      io.unobserve(e.target);
    });
  }, { threshold: 0 });
  // Watch the parent: the element itself is shifted while it is hidden.
  animated.forEach((el) => {
    const p = el.parentElement;
    (p.__motion ||= []).push(el);
    io.observe(el.getBoundingClientRect().height ? el : p);
    if (el.getBoundingClientRect().height) (el.__motion ||= []).push(el);
  });

  // 2. Menu highlight follows the section in view (home page).
  const items = [...document.querySelectorAll('#comp-kk6d2otv li[data-index]')]
    .map((li) => ({ li, a: li.querySelector('a') })).filter((x) => x.a);
  const targets = items.map((x) => {
    const id = x.a.getAttribute('href').split('#')[1];
    return { ...x, el: id && document.getElementById(id) };
  });
  if (targets.some((t) => t.el)) {
    const mark = () => {
      let on = targets[0], best = -1;
      const end = innerHeight + scrollY >= document.documentElement.scrollHeight - 2;
      targets.forEach((t) => {
        if (!t.el) return;
        const top = t.el.getBoundingClientRect().top + scrollY;
        if ((top <= scrollY + 5 || end) && top > best) { best = top; on = t; }
      });
      targets.forEach((t) => {
        t.li.dataset.state = t === on ? 'menu selected  link' : 'menu false  link';
        t === on ? t.a.setAttribute('aria-current', 'page') : t.a.removeAttribute('aria-current');
      });
    };
    addEventListener('scroll', mark, { passive: true });
    mark();
  }

  // 3. Mobile menu.
  const btn = document.getElementById('MENU_AS_CONTAINER_TOGGLE');
  const menu = document.getElementById('MENU_AS_CONTAINER');
  if (btn && menu) {
    const overlay = document.getElementById('overlay-MENU_AS_CONTAINER');
    const box = document.getElementById('container-MENU_AS_CONTAINER');
    const set = (open) => {
      btn.classList.toggle('d0L2ow', open);
      btn.firstElementChild.classList.toggle('d0L2ow', open);
      btn.querySelector('.pp3XSB').classList.toggle('sqDofR', open);
      btn.setAttribute('aria-label', open ? 'Close navigation menu' : 'Open navigation menu');
      menu.classList.toggle('I_VSKP', open);
      menu.dataset.undisplayed = String(!open);
      overlay.style.cssText = open ? 'opacity:1;visibility:inherit' : '';
      box.style.visibility = open ? 'inherit' : '';
      document.body.classList.toggle('siteScrollingBlockedIOSFix', open);
    };
    const toggle = () => set(!menu.classList.contains('I_VSKP'));
    btn.addEventListener('click', toggle);
    btn.addEventListener('keydown', (e) => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); toggle(); } });
    overlay.addEventListener('click', () => set(false));
    menu.addEventListener('click', (e) => e.target.closest('a') && set(false));
    addEventListener('keydown', (e) => e.key === 'Escape' && set(false));
  }

  // 4. Background video: some browsers need muted set from script to autoplay.
  document.querySelectorAll('video').forEach((v) => { v.muted = true; v.play().catch(() => {}); });
})();
