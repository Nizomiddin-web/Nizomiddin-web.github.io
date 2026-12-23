{
  const $ = s => document.querySelector(s), $$ = s => [...document.querySelectorAll(s)];
  const calm = matchMedia('(prefers-reduced-motion: reduce)');
  const clamp = (v, a, b) => Math.max(a, Math.min(b, v));

  // --- Tablar: sichqoncha, barmoq, strelkalar, Home va End ---
  const tabs = (list, onPick) => {
    const all = [...list.querySelectorAll('[role=tab]')];
    const panel = t => document.getElementById(t.getAttribute('aria-controls'));
    const pick = (tab, focus) => {
      for (const t of all) {
        const on = t === tab;
        t.setAttribute('aria-selected', on);
        t.tabIndex = on ? 0 : -1;
        panel(t).hidden = !on;
      }
      if (focus) tab.focus({ preventScroll: true });
      if (list.scrollWidth > list.clientWidth + 1) {
        const box = list.getBoundingClientRect(), at = tab.getBoundingClientRect();
        if (at.left < box.left + 16) list.scrollLeft += at.left - box.left - 20;
        else if (at.right > box.right - 16) list.scrollLeft += at.right - box.right + 20;
      }
      onPick(tab, panel(tab));
    };
    list.addEventListener('click', e => { const t = e.target.closest('[role=tab]'); if (t) pick(t); });
    list.addEventListener('keydown', e => {
      const i = all.indexOf(document.activeElement), n = all.length;
      const to = { ArrowDown: i + 1, ArrowRight: i + 1, ArrowUp: i - 1, ArrowLeft: i - 1, Home: 0, End: n - 1 }[e.key];
      if (i < 0 || to === undefined) return;
      e.preventDefault();
      pick(all[(to + n) % n], true);
    });
    all.forEach((t, i) => { panel(t).hidden = i > 0; });
  };

  // --- Ilovalar: portret atrofida sochilgan, sahifa surilganda panelga joylashadi ---
  // x, y: portret ramkasiga nisbatan markaz (0..1), s: kattalik, r: burilish, z: chuqurlik
  const SPOTS = [
    [-0.13, 0.05, 1.05, -12, 1], [0.13, -0.17, 0.82, 9, .5], [0.87, -0.15, 1, 12, .9], [1.13, 0.1, 0.8, -9, .4],
    [1.17, 0.42, 1.08, 8, 1], [1.12, 0.77, 0.84, -14, .6], [0.94, 1.09, 1.02, 10, .8], [0.66, 1.15, 0.78, -7, .4],
    [0.36, 1.13, 0.98, 7, .9], [0.07, 1.1, 0.84, -11, .5], [-0.16, 0.92, 1.02, 13, .8], [-0.2, 0.36, 0.8, 8, .4],
  ];
  const box = $('#tiles'), tiles = $$('.tile'), portrait = $('#portrait .frame'), win = $('#window');
  let spots = [], endAt = 1, burst = 1, px = 0, py = 0, queued = false;

  const pageBox = el => { // transform ta'sirisiz joylashuv
    let x = 0, y = 0;
    for (let n = el; n; n = n.offsetParent) { x += n.offsetLeft; y += n.offsetTop; }
    return { x, y, w: el.offsetWidth, h: el.offsetHeight };
  };
  const measure = () => {
    const p = pageBox(portrait), vw = document.documentElement.clientWidth;
    spots = tiles.map((t, i) => {
      const [fx, fy, s, r, z] = SPOTS[i], icon = t.firstElementChild, home = pageBox(t), size = icon.offsetWidth;
      const hx = home.x + home.w / 2, hy = home.y + size / 2, half = size * s * 0.6;
      const x = clamp(p.x + fx * p.w, half + 4, vw - half - 4), y = p.y + fy * p.h;
      return { dx: x - hx, dy: y - hy, cx: p.x + p.w / 2 - x, cy: p.y + p.h / 2 - y, s, r, z, oy: size / 2 };
    });
    tiles.forEach((t, i) => { t.style.transformOrigin = `50% ${spots[i].oy}px`; });
    endAt = Math.max(120, pageBox(box).y - innerHeight * 0.52);
    draw();
  };
  const draw = () => {
    queued = false;
    steps();
    if (calm.matches) { for (const t of tiles) t.style.transform = ''; box.classList.remove('flying'); box.style.removeProperty('--label'); return; }
    const p = clamp(scrollY / endAt, 0, 1);
    tiles.forEach((t, i) => {
      const o = spots[i], late = (i % 4) * 0.06 + Math.floor(i / 4) * 0.03;
      const q = clamp((p - late) / (1 - 0.27), 0, 1), k = 1 - q * q * (3 - 2 * q), b = 1 - burst;
      if (!k) { t.style.transform = ''; return; }
      const x = (o.dx + o.cx * b + px * o.z * 22) * k, y = (o.dy + o.cy * b + py * o.z * 22) * k;
      t.style.transform = `translate(${x.toFixed(1)}px,${y.toFixed(1)}px) rotate(${(o.r * k + b * 90).toFixed(1)}deg) scale(${(1 + (o.s * burst - 1) * k).toFixed(3)})`;
    });
    box.classList.toggle('flying', p < 0.98);
    box.style.setProperty('--label', clamp((p - 0.8) * 5, 0, 1));
  };
  const ask = () => { if (!queued) { queued = true; requestAnimationFrame(draw); } };

  // --- Jarayon bosqichlari surilishga qarab yonadi ---
  const stepList = $('#steps'), stepItems = [...stepList.children];
  const steps = () => {
    const vh = innerHeight, wide = stepItems[0].offsetTop === stepItems[1].offsetTop;
    const r = stepList.getBoundingClientRect(), done = calm.matches ? 1 : clamp((vh * 0.88 - r.top) / (vh * 0.45), 0, 1);
    stepItems.forEach((li, i) => li.classList.toggle('on', wide || calm.matches ? done > i / 5 : li.getBoundingClientRect().top < vh * 0.72));
  };

  measure();
  new ResizeObserver(measure).observe(document.body);
  document.fonts?.ready.then(measure);
  addEventListener('scroll', ask, { passive: true });
  addEventListener('resize', measure);
  calm.addEventListener('change', measure);
  $('#bosh').addEventListener('pointermove', e => {
    if (e.pointerType !== 'mouse') return;
    px = e.clientX / innerWidth * 2 - 1; py = e.clientY / innerHeight * 2 - 1;
    ask();
  });

  // Ochilish: ikonkalar portret ortidan otilib chiqadi (bir marta)
  if (!calm.matches && !document.hidden && scrollY < 40) {
    burst = 0; draw();
    let t0;
    const pop = now => {
      t0 ??= now;
      const t = clamp((now - t0 - 350) / 900, 0, 1), c = 1.4;
      burst = t ? 1 + (c + 1) * (t - 1) ** 3 + c * (t - 1) ** 2 : 0;
      draw();
      if (t < 1) requestAnimationFrame(pop); else burst = 1;
    };
    requestAnimationFrame(pop);
    setTimeout(() => { if (burst !== 1 && document.hidden) { burst = 1; draw(); } }, 1600);
  }

  // Ilova oynasi bosilgan ikonkadan ochiladi
  tabs(box, (tab, app) => {
    const top = win.getBoundingClientRect(), far = scrollY < endAt - 10;
    if (far) $('#odoo').scrollIntoView();
    else if (top.top > innerHeight - 160) win.scrollIntoView({ block: 'nearest' });
    if (calm.matches || far) return;
    const i = tab.firstElementChild.getBoundingClientRect(), x = i.x + i.width / 2 - top.x, y = i.y + i.height / 2 - top.y;
    app.animate([{ clipPath: `circle(0 at ${x}px ${y}px)` }, { clipPath: `circle(${Math.hypot(top.width, top.height) + Math.hypot(x, y)}px at ${x}px ${y}px)` }],
      { duration: 650, easing: 'cubic-bezier(.3,0,.2,1)' });
  });

  tabs($('#quotes'), (_, talk) => {
    talk.classList.remove('play');
    void talk.offsetWidth;
    talk.classList.add('play');
  });

  // --- Ekranlar to'plami ---
  const shots = $$('#stack img'), picks = $$('#picks button');
  const front = n => {
    shots.forEach((s, i) => { s.dataset.at = (i - n + shots.length) % shots.length; });
    picks.forEach((b, i) => b.setAttribute('aria-pressed', i === n));
  };
  picks.forEach((b, i) => b.addEventListener('click', () => front(i)));
  shots.forEach((s, i) => s.addEventListener('click', () => front(s.dataset.at === '0' ? (i + 1) % shots.length : i)));

  // --- Menyuda joriy bo'lim, til almashganda shu bo'limda qolish ---
  const links = $$('nav a'), langs = $$('.langs a').map(a => [a, a.getAttribute('href')]);
  const seen = new IntersectionObserver(es => {
    for (const e of es) if (e.isIntersecting) {
      links.forEach(a => a.classList.toggle('here', a.hash === '#' + e.target.id));
      langs.forEach(([a, href]) => { a.href = e.target.id === 'bosh' ? href : `${href}#${e.target.id}`; });
    }
  }, { rootMargin: '-45% 0px -50%' });
  $$('main > section').forEach(s => seen.observe(s));
}
