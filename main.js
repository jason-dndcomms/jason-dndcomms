// 헤더/맨위로
const toTop = document.querySelector('.totop');
addEventListener('scroll', () => toTop.classList.toggle('show', scrollY > 500));

// 모바일 메뉴
const menu = document.getElementById('menu');
document.getElementById('burger').onclick = () => menu.classList.toggle('open');
menu.querySelectorAll('.sub a, .btn-sm').forEach(a => a.addEventListener('click', () => menu.classList.remove('open')));

// 스크롤 등장
const io = new IntersectionObserver(es => es.forEach(e => {
  if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); }
}), { threshold: .12 });
document.querySelectorAll('.reveal').forEach((el, i) => { el.style.transitionDelay = (i % 3) * 80 + 'ms'; io.observe(el); });

// 히어로 슬라이더
const hero = document.getElementById('hero');
if (hero) {
  const slides = [...hero.querySelectorAll('.slide')], dots = [...hero.querySelectorAll('.dots i')];
  let cur = 0, timer;
  const go = n => {
    cur = (n + slides.length) % slides.length;
    slides.forEach((s, i) => s.classList.toggle('on', i === cur));
    dots.forEach((d, i) => d.classList.toggle('on', i === cur));
  };
  const auto = () => { clearInterval(timer); if (!matchMedia('(prefers-reduced-motion: reduce)').matches) timer = setInterval(() => go(cur + 1), 6500); };
  hero.querySelector('.prev').onclick = () => { go(cur - 1); auto(); };
  hero.querySelector('.next').onclick = () => { go(cur + 1); auto(); };
  dots.forEach((d, i) => d.onclick = () => { go(i); auto(); });
  auto();
}

// 문의 폼 → 이메일 전송 (send_mail.php)
const form = document.getElementById('form');
if (form) form.addEventListener('submit', async e => {
  e.preventDefault();
  const ok = document.getElementById('ok'), btn = form.querySelector('button');
  btn.disabled = true; ok.hidden = false; ok.textContent = '전송 중입니다...';
  try {
    const r = await fetch(form.action, { method: 'POST', headers: { Accept: 'application/json' }, body: new FormData(form) });
    const d = await r.json();
    ok.textContent = d.message;
    if (d.ok) form.reset();
  } catch (_) {
    ok.textContent = '전송에 실패했습니다. jason@dndcomms.co.kr 로 직접 보내 주세요.';
  }
  btn.disabled = false;
});
