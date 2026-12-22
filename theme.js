// Finviora Consultants theme: header shadow on scroll, gentle reveal of sections as they scroll into view.
(() => {
  const header = document.querySelector('header');
  if (header) {
    const onScroll = () => header.classList.toggle('scrolled', scrollY > 8);
    addEventListener('scroll', onScroll, { passive: true });
    onScroll();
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
