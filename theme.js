// Gowda & Co. Accounting theme: header shadow on scroll, gentle reveal of sections as they scroll into view.
(() => {
  const header = document.querySelector('header');
  if (header) {
    const onScroll = () => header.classList.toggle('scrolled', scrollY > 8);
    addEventListener('scroll', onScroll, { passive: true });
    onScroll();
  }
  // menu button on Tools, Resources, Articles and article pages
  const btn = document.querySelector('header.sub .menu-btn'), nav = document.getElementById('sitenav');
  if (btn && nav) {
    const set = open => { nav.classList.toggle('visible', open); btn.setAttribute('aria-expanded', String(open)); btn.textContent = open ? 'Close' : 'Menu'; };
    btn.addEventListener('click', e => { e.stopPropagation(); set(!nav.classList.contains('visible')); });
    document.addEventListener('click', e => { if (!nav.contains(e.target)) set(false); });
    document.addEventListener('keydown', e => { if (e.key === 'Escape' && nav.classList.contains('visible')) { set(false); btn.focus(); } });
  }
  if (!('IntersectionObserver' in window) || matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  const targets = document.querySelectorAll(
    'main section > *, main > section > div, .post-card, .rel a, .post-body, .side .box, footer > *'
  );
  const io = new IntersectionObserver(entries => {
    for (const e of entries) if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); }
  }, { threshold: 0 });
  for (const el of targets) {
    const r = el.getBoundingClientRect();
    if (r.top < innerHeight) continue; // already on screen: never hide it
    el.classList.add('reveal');
    io.observe(el);
  }
})();
