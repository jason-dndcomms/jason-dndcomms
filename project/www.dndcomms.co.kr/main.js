// 헤더 스크롤 효과
const header = document.getElementById('header');
const onScroll = () => header.classList.toggle('solid', scrollY > 30);
addEventListener('scroll', onScroll); onScroll();

// 모바일 메뉴
const menu = document.getElementById('menu');
document.getElementById('burger').onclick = () => menu.classList.toggle('open');
menu.querySelectorAll('a').forEach(a => a.onclick = () => menu.classList.remove('open'));

// 스크롤 등장 애니메이션
const io = new IntersectionObserver(es => es.forEach(e => {
  if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); }
}), { threshold: .15 });
document.querySelectorAll('.reveal').forEach((el, i) => {
  el.style.transitionDelay = (i % 3) * 80 + 'ms';
  io.observe(el);
});

// 포트폴리오 필터
document.getElementById('filters').addEventListener('click', e => {
  const b = e.target.closest('button'); if (!b) return;
  document.querySelectorAll('#filters button').forEach(x => x.classList.toggle('on', x === b));
  document.querySelectorAll('.work').forEach(w =>
    w.classList.toggle('hide', b.dataset.f !== 'all' && w.dataset.c !== b.dataset.f));
});

// 문의 폼 (데모)
document.getElementById('form').addEventListener('submit', e => {
  e.preventDefault();
  document.getElementById('ok').hidden = false;
  e.target.reset();
});

// 히어로 네트워크 파티클
(() => {
  const c = document.getElementById('net'), x = c.getContext('2d');
  let w, h, pts;
  const init = () => {
    w = c.width = c.offsetWidth; h = c.height = c.offsetHeight;
    pts = Array.from({ length: Math.min(80, w / 18 | 0) }, () => ({
      x: Math.random() * w, y: Math.random() * h,
      vx: (Math.random() - .5) * .4, vy: (Math.random() - .5) * .4
    }));
  };
  const draw = () => {
    x.clearRect(0, 0, w, h);
    pts.forEach((p, i) => {
      p.x += p.vx; p.y += p.vy;
      if (p.x < 0 || p.x > w) p.vx *= -1;
      if (p.y < 0 || p.y > h) p.vy *= -1;
      x.fillStyle = 'rgba(25,211,197,.7)';
      x.beginPath(); x.arc(p.x, p.y, 1.8, 0, 7); x.fill();
      for (let j = i + 1; j < pts.length; j++) {
        const q = pts[j], d = Math.hypot(p.x - q.x, p.y - q.y);
        if (d < 130) {
          x.strokeStyle = `rgba(47,107,255,${.35 * (1 - d / 130)})`;
          x.beginPath(); x.moveTo(p.x, p.y); x.lineTo(q.x, q.y); x.stroke();
        }
      }
    });
    requestAnimationFrame(draw);
  };
  addEventListener('resize', init); init();
  if (!matchMedia('(prefers-reduced-motion: reduce)').matches) draw();
})();
