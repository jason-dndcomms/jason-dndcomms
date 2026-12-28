const $ = s => document.querySelector(s), $$ = s => [...document.querySelectorAll(s)];
const calm = matchMedia('(prefers-reduced-motion: reduce)').matches;

// 헤더 · 모바일 메뉴
const top_ = $('#top'), nav = $('#nav'), burger = $('.burger');
const solid = () => top_.classList.toggle('solid', scrollY > 20);
addEventListener('scroll', solid, { passive: true }); solid();
const setMenu = open => { nav.classList.toggle('open', open); burger.setAttribute('aria-expanded', open); if (open) top_.classList.add('solid'); else solid(); };
burger.onclick = () => setMenu(!nav.classList.contains('open'));
$$('#nav a').forEach(a => a.addEventListener('click', () => setMenu(false)));

// 등장 효과 · 현재 메뉴 표시
const show = new IntersectionObserver(es => es.forEach(e => {
  if (e.isIntersecting) { e.target.classList.add('in'); show.unobserve(e.target); }
}), { threshold: .1 });
$$('.reveal').forEach(el => show.observe(el));
const spy = new IntersectionObserver(es => es.forEach(e => {
  if (e.isIntersecting) $$('#nav a').forEach(a => a.classList.toggle('on', a.hash === '#' + e.target.id));
}), { rootMargin: '-45% 0px -50% 0px' });
$$('.sec').forEach(s => spy.observe(s));

// 숫자 카운트업
if (!calm) $$('[data-count]').forEach(el => new IntersectionObserver(([e], o) => {
  if (!e.isIntersecting) return;
  o.disconnect();
  const end = +el.dataset.count, t0 = performance.now();
  const tick = t => { const p = Math.max(0, Math.min((t - t0) / 1200, 1)); el.textContent = Math.round(end * (1 - (1 - p) ** 3)); if (p < 1) requestAnimationFrame(tick); };
  requestAnimationFrame(tick);
}).observe(el));

// 포트폴리오 필터
$('.filters').addEventListener('click', e => {
  const b = e.target.closest('button'); if (!b) return;
  $$('.filters button').forEach(x => x.classList.toggle('on', x === b));
  $$('.pj').forEach(p => p.hidden = b.dataset.f !== 'all' && p.dataset.c !== b.dataset.f);
});

// 카드 빛 따라가기
$$('.card').forEach(c => c.addEventListener('pointermove', e => {
  const r = c.getBoundingClientRect();
  c.style.setProperty('--x', e.clientX - r.left + 'px');
  c.style.setProperty('--y', e.clientY - r.top + 'px');
}));

// 히어로 별자리
const cv = $('#sky'), g = cv.getContext('2d');
let w, h, stars, raf;
function resize() {
  const d = Math.min(devicePixelRatio || 1, 2);
  w = cv.clientWidth; h = cv.clientHeight;
  cv.width = w * d; cv.height = h * d; g.setTransform(d, 0, 0, d, 0, 0);
  stars = Array.from({ length: Math.min(120, w * h / 11000 | 0) }, () => ({
    x: Math.random() * w, y: Math.random() * h, vx: (Math.random() - .5) * .25, vy: (Math.random() - .5) * .25, r: Math.random() * 1.4 + .4 }));
  draw();
}
function draw() {
  g.clearRect(0, 0, w, h);
  stars.forEach((s, i) => {
    s.x = (s.x + s.vx + w) % w; s.y = (s.y + s.vy + h) % h;
    g.fillStyle = '#cfe0ff'; g.beginPath(); g.arc(s.x, s.y, s.r, 0, 7); g.fill();
    for (let j = i + 1; j < stars.length; j++) {
      const t = stars[j], d = Math.hypot(s.x - t.x, s.y - t.y);
      if (d < 110) { g.strokeStyle = `rgba(110,150,255,${(1 - d / 110) * .3})`; g.beginPath(); g.moveTo(s.x, s.y); g.lineTo(t.x, t.y); g.stroke(); }
    }
  });
}
const loop = () => { draw(); raf = requestAnimationFrame(loop); };
let width = 0;
addEventListener('resize', () => { if (cv.clientWidth !== width) { width = cv.clientWidth; resize(); } });
width = cv.clientWidth; resize();
if (!calm) new IntersectionObserver(([e]) => { cancelAnimationFrame(raf); if (e.isIntersecting) loop(); }).observe(cv);
