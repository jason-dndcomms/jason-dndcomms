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

// 문의 폼 → 이메일 전송
document.getElementById('form').addEventListener('submit', async e => {
  e.preventDefault();
  const f = e.target, ok = document.getElementById('ok'), btn = f.querySelector('button');
  btn.disabled = true; ok.hidden = false; ok.textContent = '전송 중입니다...';
  try {
    const r = await fetch(f.action, { method: 'POST', headers: { Accept: 'application/json' }, body: new FormData(f) });
    const d = await r.json();
    ok.textContent = d.message;
    if (d.ok) f.reset();
  } catch (_) {
    ok.textContent = '전송에 실패했습니다. jason@dndcomms.co.kr 로 직접 보내 주세요.';
  }
  btn.disabled = false;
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
