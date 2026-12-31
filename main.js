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
  let go = n => {
    cur = (n + slides.length) % slides.length;
    slides.forEach((s, i) => s.classList.toggle('on', i === cur));
    dots.forEach((d, i) => d.classList.toggle('on', i === cur));
  };
  const auto = () => { clearInterval(timer); if (!matchMedia('(prefers-reduced-motion: reduce)').matches) timer = setInterval(() => go(cur + 1), 6500); };
  hero.querySelector('.prev').onclick = () => { go(cur - 1); auto(); };
  hero.querySelector('.next').onclick = () => { go(cur + 1); auto(); };
  dots.forEach((d, i) => d.onclick = () => { go(i); auto(); });
  // 모바일: 좌우 스와이프(세로 스크롤은 그대로 둠)
  let sx = 0, sy = 0, moved = false;
  hero.addEventListener('touchstart', e => { sx = e.touches[0].clientX; sy = e.touches[0].clientY; moved = false; clearInterval(timer); }, { passive: true });
  hero.addEventListener('touchmove', e => { if (Math.abs(e.touches[0].clientX - sx) > 12) moved = true; }, { passive: true });
  hero.addEventListener('touchend', e => {
    const dx = e.changedTouches[0].clientX - sx, dy = e.changedTouches[0].clientY - sy;
    if (Math.abs(dx) > 45 && Math.abs(dx) > Math.abs(dy) * 1.2) go(cur + (dx < 0 ? 1 : -1));
    auto();
  }, { passive: true });
  // 현재 위치 표시(01 / 총 개수)
  const cnt = hero.querySelector('.hcount');
  if (cnt) { const upd = () => cnt.textContent = String(cur + 1).padStart(2, '0') + ' / ' + slides.length; const g0 = go; go = n => { g0(n); upd(); }; upd(); }
  auto();
}

// 서비스 찾기(필터)
document.querySelectorAll('[data-finder]').forEach(f => {
  const sel = { need: '*', biz: '*' };
  const cards = [...f.querySelectorAll('.fcard')], cnt = f.querySelector('.fcount b'), empty = f.querySelector('.fempty');
  const apply = () => {
    let n = 0;
    cards.forEach(c => {
      const nd = c.dataset.need.split('|'), bz = c.dataset.biz.split('|');
      const ok = (sel.need === '*' || nd.includes(sel.need)) && (sel.biz === '*' || bz.includes(sel.biz) || bz.includes('*'));
      c.classList.toggle('hide', !ok);
      if (ok) { n++; c.classList.remove('pop'); void c.offsetWidth; c.classList.add('pop'); }
    });
    cnt.textContent = n; empty.hidden = n > 0;
  };
  f.querySelectorAll('.chips').forEach(row => row.addEventListener('click', e => {
    const b = e.target.closest('.chip'); if (!b) return;
    row.querySelectorAll('.chip').forEach(x => x.classList.toggle('on', x === b));
    sel[row.dataset.row] = b.dataset.v; apply();
  }));
});

// 문의 폼 → 이메일 전송 (send_mail.php)
const form = document.getElementById('form');
const loadedAt = Date.now();  // 봇 방지: 페이지를 연 시각
if (form) form.addEventListener('submit', async e => {
  e.preventDefault();
  const ok = document.getElementById('ok'), btn = form.querySelector('button');
  btn.disabled = true; ok.hidden = false; ok.textContent = '전송 중입니다...';
  try {
    const r = await fetch(form.action, { method: 'POST', headers: { Accept: 'application/json' }, body: (() => { const fd = new FormData(form); fd.append('_t', String(Date.now() - loadedAt)); return fd; })() });
    const d = await r.json();
    ok.textContent = d.message;
    if (d.ok) form.reset();
  } catch (_) {
    ok.textContent = '전송에 실패했습니다. jason@dndcomms.co.kr 로 직접 보내 주세요.';
  }
  btn.disabled = false;
});

// 공지사항: 분류 필터 · 전체 펼치기
const nf = document.getElementById('nfilters');
if (nf) {
  const items = [...document.querySelectorAll('#notices > li')];
  nf.addEventListener('click', e => {
    const b = e.target.closest('button'); if (!b || b.id === 'expand') return;
    nf.querySelectorAll('button[data-f]').forEach(x => x.classList.toggle('on', x === b));
    items.forEach(li => li.classList.toggle('hide', b.dataset.f !== 'all' && li.dataset.c !== b.dataset.f));
  });
  const ex = document.getElementById('expand');
  ex.addEventListener('click', () => {
    const open = ex.dataset.open !== '1';
    items.forEach(li => { const d = li.querySelector('details'); if (d) d.open = open; });
    ex.dataset.open = open ? '1' : '0'; ex.textContent = open ? '전체 접기' : '전체 펼치기';
  });
}
