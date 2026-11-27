/* Lớp GSAP cho slide Buổi 2. HTML là trạng thái cuối; GSAP chỉ dựng cảnh vào, rời slide thì revert.
   Nghe sự kiện 'deck:go' do script điều hướng phát ra. Máy không chạy được GSAP vẫn xem đủ slide (CSS cũ). */
(() => {
  // Slide trình chiếu: chạy hiệu ứng kể cả khi Windows tắt Animation effects; thêm ?tinh vào URL để tắt.
  if (!window.gsap || /[?&]tinh\b/.test(location.search)) return;
  document.documentElement.classList.add('gsap');
  gsap.registerPlugin(SplitText, DrawSVGPlugin, ScrambleTextPlugin, MotionPathPlugin);

  const $$ = (sel, el) => [...el.querySelectorAll(sel)];
  let live = null;

  const clean = () => {
    if (!live) return;
    live.loops.forEach(l => { l.revert ? l.revert() : l.kill(); });
    live.tl.revert();
    live.splits.forEach(s => s.revert());
    live.extra.forEach(e => e.remove());
    live = null;
  };

  // Cách vào theo vai của phần tử
  const vfor = x => {
    const c = x.classList, a = x.dataset.a;
    if (c.contains('stepb')) return { scaleY: 0, transformOrigin: '50% 100%', ease: 'elastic.out(1,0.55)', duration: 1.3 };
    if (c.contains('rule')) return { y: 140, rotate: -6, opacity: 0, ease: 'back.out(1.4)', duration: 0.9 };
    if (x.matches('.tbl tbody tr')) return { x: -50, opacity: 0, ease: 'power3.out', duration: 0.55 };
    if (x.matches('.check li, .limits li')) return { x: -36, opacity: 0, ease: 'power3.out', duration: 0.5 };
    if (x.matches('.tree > div, .mdfile > div')) return { x: -18, opacity: 0, ease: 'power2.out', duration: 0.35 };
    if (c.contains('prompt')) return { y: 60, opacity: 0, rotateX: -12, transformPerspective: 900, ease: 'power3.out', duration: 0.8 };
    if (c.contains('fline')) return { scaleX: 0, transformOrigin: '0 50%', ease: 'power2.inOut', duration: 0.5 };
    if (a === 'left') return { x: -110, opacity: 0, ease: 'power3.out', duration: 0.9 };
    if (a === 'right') return { x: 110, opacity: 0, ease: 'power3.out', duration: 0.9 };
    if (a === 'pop') return { scale: 0.4, opacity: 0, ease: 'back.out(2)', duration: 0.7 };
    if (a === 'grow') return { scaleY: 0, transformOrigin: '50% 100%', ease: 'elastic.out(1,0.6)', duration: 1.2 };
    if (a === 'growx') return { scaleX: 0, transformOrigin: '0 50%', ease: 'power3.out', duration: 0.8 };
    if (a === 'type') return { clipPath: 'inset(0 100% 0 0)', ease: 'steps(18)', duration: 0.45 };
    if (a === 'stamp') return { scale: 2.6, rotate: -18, opacity: 0, ease: 'back.out(2.5)', duration: 0.6 };
    return { y: 56, opacity: 0, ease: 'power3.out', duration: 0.75 };
  };

  function base(el, ctx) {
    const tl = ctx.tl;
    // Eyebrow trượt vào, tiêu đề bật lên từng chữ
    tl.from($$('.eyebrow', el), { x: -50, opacity: 0, duration: 0.6, ease: 'power3.out', stagger: 0.1 }, 0);
    $$('h1, h2', el).forEach(h => {
      const s = SplitText.create(h, { type: 'words' });
      ctx.splits.push(s);
      tl.from(s.words, { yPercent: 120, opacity: 0, rotate: 6, duration: 0.75, ease: 'back.out(1.8)', stagger: 0.045 }, 0.08);
    });
    // Phần còn lại theo thứ tự trên trang
    const skip = new Set($$('h1, h2, .eyebrow, .frag', el));
    const list = [...new Set($$('[data-a], .stepb, .rule, .tbl tbody tr, .check li, .limits li, .tree > div, .mdfile > div, .fline', el))]
      .filter(x => !skip.has(x) && !x.closest('.frag') && !x.closest('.foot'));
    const step = Math.min(0.09, 1.9 / Math.max(list.length, 1));
    list.forEach((x, i) => tl.from(x, vfor(x), 0.35 + i * step));
    // Câu lệnh hiện như đang được gõ ra: khung mở từ trên xuống
    $$('.prompt pre', el).forEach((p, i) => tl.from(p, { clipPath: 'inset(0 0 100% 0)', duration: 0.9, ease: 'power2.out' }, 0.7 + i * 0.25));
    // Dấu tick tự vẽ
    const ticks = $$('.check li i svg path', el);
    if (ticks.length) tl.from(ticks, { drawSVG: '0%', duration: 0.4, ease: 'power2.out', stagger: step }, 0.6);
    tl.from($$('.foot', el), { opacity: 0, duration: 0.6 }, 0.9);
  }

  const SCENES = {
    // Bìa: bốn ô logo rơi xuống nảy, rồi lơ lửng
    cover(el, ctx) {
      const q = $$('.mark-q', el);
      ctx.tl.from(q, { y: -620, x: () => gsap.utils.random(-260, 260), rotate: () => gsap.utils.random(-120, 120), opacity: 0,
        duration: 1.5, ease: 'bounce.out', stagger: 0.14 }, 0.2);
      ctx.tl.from($$('.meta span', el), { scale: 0.3, opacity: 0, ease: 'back.out(2.2)', duration: 0.5, stagger: 0.08 }, 1.0);
      ctx.loops.push(gsap.to(q, { y: -10, duration: 1.8, ease: 'sine.inOut', yoyo: true, repeat: -1, stagger: { each: 0.3 }, delay: 2.2 }));
    },
    // Bạn nói -> Claude mở skill -> kết quả: một chấm sáng chạy dọc ba nút
    skillflow(el, ctx) { runner(el, ctx, true); },
    // Vòng lặp làm tay -> đóng gói: chấm sáng chạy qua bốn trạm
    loop(el, ctx) { runner(el, ctx, false); },
    // Tấm biển description: thẻ xấu rung lắc, thẻ tốt giải mã chữ rồi phát sáng
    sign(el, ctx) {
      const bad = el.querySelector('.vs .before'), good = el.querySelector('.vs .after'), mono = good.querySelector('.mono');
      ctx.tl.to(bad, { keyframes: { x: [-10, 10, -7, 7, -3, 0] }, duration: 0.6, ease: 'none' }, 1.6);
      ctx.tl.to(mono, { duration: 2.4, scrambleText: { text: mono.textContent, chars: 'lowerCase', revealDelay: 0.3, speed: 0.6 } }, 1.0);
      ctx.loops.push(gsap.to(good, { boxShadow: '0 0 0 14px rgba(240,57,58,.12), 0 30px 60px -30px rgba(240,57,58,.45)', duration: 1.4,
        ease: 'sine.inOut', yoyo: true, repeat: -1, delay: 3.4 }));
    },
    // 5 bước: hàng "Đóng gói" đóng dấu xuống
    five(el, ctx) {
      const rows = $$('.tbl tbody tr', el), last = rows[rows.length - 1];
      ctx.tl.fromTo(last, { scale: 1.12, backgroundColor: '#FFE3A3' }, { scale: 1, backgroundColor: 'rgba(255,227,163,.35)', duration: 0.7, ease: 'back.out(3)' }, '>+0.2');
    },
    // Gọi đích danh: phím / bật lên, lệnh được gõ ra
    trigger(el, ctx) {
      const cmd = el.querySelector('.card .mono');
      ctx.tl.from(el.querySelector('kbd'), { scale: 0, rotate: -30, ease: 'back.out(3)', duration: 0.6 }, 0.9);
      ctx.tl.to(cmd, { duration: 1.6, scrambleText: { text: cmd.textContent, chars: 'abcdefghijklmnopqrstuvwxyz-/', revealDelay: 0.2, speed: 0.8 } }, 1.1);
    },
    // Kết: chữ Hỏi đáp rơi từng ký tự
    qa(el, ctx) {
      const qa = el.querySelector('.qa');
      const s = SplitText.create(qa, { type: 'chars' });
      ctx.splits.push(s);
      ctx.tl.from(s.chars, { y: -420, rotate: () => gsap.utils.random(-50, 50), opacity: 0, duration: 1.3, ease: 'bounce.out', stagger: 0.07 }, 0.9);
      ctx.tl.from($$('.skills span', el), { scale: 0.3, opacity: 0, ease: 'back.out(2.2)', duration: 0.5, stagger: 0.1 }, 0.5);
    },
  };

  // Chấm sáng chạy qua các nút .fnode, nút nào được chạm thì sáng lên
  function runner(el, ctx, vertical) {
    const flow = el.querySelector('.flow'), nodes = $$('.fnode', flow);
    if (getComputedStyle(flow).position === 'static') { flow.style.position = 'relative'; ctx.extra.push({ remove: () => { flow.style.position = ''; } }); }
    const dot = document.createElement('i');
    dot.style.cssText = 'position:absolute;left:0;top:0;width:22px;height:22px;margin:-11px 0 0 -11px;border-radius:50%;background:#F09A00;box-shadow:0 0 0 6px rgba(240,154,0,.25),0 0 28px 6px rgba(240,154,0,.7);z-index:5;pointer-events:none;opacity:0';
    flow.appendChild(dot);
    ctx.extra.push(dot);
    const pts = nodes.map(n => vertical
      ? { x: n.offsetLeft + n.offsetWidth / 2, y: n.offsetTop - 4 }
      : { x: n.offsetLeft + n.offsetWidth / 2, y: n.offsetTop + n.offsetHeight + 16 });
    const lit = { borderColor: '#F09A00', backgroundColor: 'rgba(240,154,0,.16)', scale: 1.05, duration: 0.3, ease: 'back.out(2)' };
    const off = { borderColor: '', backgroundColor: '', scale: 1, duration: 0.4 };
    const t = gsap.timeline({ repeat: -1, repeatDelay: 0.8, delay: 2.0 });
    t.set(dot, { x: pts[0].x, y: pts[0].y, opacity: 1 });
    t.to(nodes[0], lit);
    for (let i = 1; i < pts.length; i++) {
      t.to(dot, { duration: 0.9, ease: 'power2.inOut', motionPath: { path: [pts[i - 1], { x: (pts[i - 1].x + pts[i].x) / 2, y: (pts[i - 1].y + pts[i].y) / 2 + (vertical ? 0 : 26) }, pts[i]], curviness: 1.2 } });
      t.to(nodes[i], lit, '<0.7');
    }
    t.to(dot, { opacity: 0, scale: 2.4, duration: 0.5 }, '+=0.4');
    t.to(nodes, off, '<');
    t.set(dot, { scale: 1 });
    ctx.loops.push(t);
  }

  addEventListener('deck:go', e => {
    clean();
    const el = e.detail.el;
    const ctx = { el, tl: gsap.timeline(), loops: [], splits: [], extra: [] };
    base(el, ctx);
    const sc = SCENES[el.dataset.scene];
    if (sc) sc(el, ctx);
    live = ctx;
  });
  // In bản phát tay: trả slide về trạng thái cuối
  addEventListener('beforeprint', clean);
  window.__scenes = { get live() { return live; } };  // để soát: __scenes.live.tl.seek(t)
})();
