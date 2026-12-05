'use strict';

(function () {
  const bundleEl = document.getElementById('i18nBundle');
  let BUNDLE = { ui: {}, cases: {}, posts: {}, article: null };
  if (bundleEl) {
    try {
      BUNDLE = Object.assign(BUNDLE, JSON.parse(bundleEl.textContent));
    } catch (_) {
      BUNDLE = { ui: {}, cases: {}, posts: {}, article: null };
    }
  }

  const LANGS = ['uz', 'ru', 'en'];
  const DEFAULT_LANG = 'en';
  let currentLang = document.documentElement.getAttribute('lang') || DEFAULT_LANG;
  if (!LANGS.includes(currentLang)) currentLang = DEFAULT_LANG;

  const reducedMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  const hooks = [];

  function langPath(lang) {
    const path = window.location.pathname;
    const stripped = path.replace(/^\/(uz|ru|en)(?=\/|$)/, '') || '/';
    if (lang === DEFAULT_LANG) return stripped;
    return `/${lang}${stripped === '/' ? '/' : stripped}`;
  }

  function relinkInternal(lang) {
    document.querySelectorAll('a[href^="/"]').forEach((a) => {
      const href = a.getAttribute('href');
      if (/^\/(static|media|api)\//.test(href) || href.startsWith('//')) return;
      const rest = href.replace(/^\/(uz|ru|en)(?=\/|#|$)/, '') || '/';
      a.setAttribute('href', lang === DEFAULT_LANG ? rest : `/${lang}${rest.startsWith('/') ? rest : '/' + rest}`);
    });
  }

  function applyLanguage(lang) {
    const strings = BUNDLE.ui && BUNDLE.ui[lang];
    if (!strings) return;
    currentLang = lang;

    document.documentElement.setAttribute('lang', strings.html_lang || lang);

    document.querySelectorAll('.lang-btn').forEach((btn) => {
      const on = btn.dataset.lang === lang;
      btn.classList.toggle('is-active', on);
      btn.setAttribute('aria-pressed', on ? 'true' : 'false');
    });

    document.querySelectorAll('[data-i18n]').forEach((el) => {
      const v = strings[el.dataset.i18n];
      if (v !== undefined) el.textContent = v;
    });
    document.querySelectorAll('[data-i18n-placeholder]').forEach((el) => {
      const v = strings[el.dataset.i18nPlaceholder];
      if (v !== undefined) el.setAttribute('placeholder', v);
    });

    document.querySelectorAll('[data-case-id]').forEach((card) => {
      const d = BUNDLE.cases && BUNDLE.cases[card.dataset.caseId] && BUNDLE.cases[card.dataset.caseId][lang];
      if (!d) return;
      card.querySelectorAll('[data-case-field]').forEach((el) => {
        const v = d[el.dataset.caseField];
        if (v !== undefined) el.textContent = v;
      });
    });

    document.querySelectorAll('[data-post-id]').forEach((card) => {
      const d = BUNDLE.posts && BUNDLE.posts[card.dataset.postId] && BUNDLE.posts[card.dataset.postId][lang];
      if (!d) return;
      card.querySelectorAll('[data-post-field]').forEach((el) => {
        const v = d[el.dataset.postField];
        if (v !== undefined) el.textContent = v;
      });
    });

    if (BUNDLE.article && BUNDLE.article[lang]) {
      const a = BUNDLE.article[lang];
      const title = document.getElementById('articleTitle');
      const sub = document.getElementById('articleSubtitle');
      const cat = document.getElementById('articleCategory');
      const prose = document.getElementById('articleProse');
      if (title) title.textContent = a.title;
      if (sub) { sub.textContent = a.subtitle || ''; sub.hidden = !a.subtitle; }
      if (cat) cat.textContent = a.category;
      if (prose) prose.innerHTML = a.content;
      document.title = `${a.title} — FunDev`;
    } else if (document.body.classList.contains('page-home') && strings.meta_title) {
      document.title = strings.meta_title;
    } else if (document.body.classList.contains('page-blog') && strings.blog_all_heading) {
      document.title = `${strings.blog_all_heading} — FunDev`;
    }

    const langInput = document.getElementById('formLangInput');
    if (langInput) langInput.value = lang;

    relinkInternal(lang);
    hooks.forEach((fn) => fn(lang));

    if (window.history && window.history.replaceState) {
      window.history.replaceState(null, '', langPath(lang) + window.location.search + window.location.hash);
    }
  }

  document.querySelectorAll('.lang-btn').forEach((btn) => {
    btn.addEventListener('click', () => applyLanguage(btn.dataset.lang));
  });

  const header = document.getElementById('siteHeader');
  const progressBar = document.getElementById('readProgress');
  const articleEl = document.querySelector('.article');

  let ticking = false;
  function onScroll() {
    if (ticking) return;
    ticking = true;
    requestAnimationFrame(() => {
      ticking = false;
      const y = window.scrollY;
      if (header) header.classList.toggle('is-scrolled', y > 8);
      if (progressBar && articleEl) {
        const start = articleEl.offsetTop;
        const total = articleEl.offsetHeight - window.innerHeight;
        const p = total > 0 ? Math.min(1, Math.max(0, (y - start) / total)) : 0;
        progressBar.style.transform = `scaleX(${p})`;
      }
    });
  }
  window.addEventListener('scroll', onScroll, { passive: true });
  onScroll();

  const menuToggle = document.getElementById('menuToggle');
  const mobileMenu = document.getElementById('mobileMenu');
  if (menuToggle && mobileMenu) {
    const setMenu = (open) => {
      mobileMenu.hidden = !open;
      menuToggle.setAttribute('aria-expanded', open ? 'true' : 'false');
      document.body.classList.toggle('menu-open', open);
      document.body.style.overflow = open ? 'hidden' : '';
    };
    menuToggle.addEventListener('click', () => setMenu(mobileMenu.hidden));
    mobileMenu.querySelectorAll('a').forEach((a) => a.addEventListener('click', () => setMenu(false)));
    document.addEventListener('keydown', (e) => {
      if (e.key === 'Escape' && !mobileMenu.hidden) {
        setMenu(false);
        menuToggle.focus();
      }
    });
    window.addEventListener('resize', () => {
      if (window.innerWidth > 1100 && !mobileMenu.hidden) setMenu(false);
    }, { passive: true });
  }

  const navLinks = Array.from(document.querySelectorAll('.nav .nav-link[href*="#"]'));
  if (navLinks.length && 'IntersectionObserver' in window) {
    const byId = new Map();
    navLinks.forEach((a) => {
      const id = a.getAttribute('href').split('#')[1];
      const sec = id && document.getElementById(id);
      if (sec) byId.set(sec, a);
    });
    if (byId.size) {
      const spy = new IntersectionObserver((entries) => {
        entries.forEach((entry) => {
          if (!entry.isIntersecting) return;
          navLinks.forEach((a) => a.classList.remove('is-active'));
          const link = byId.get(entry.target);
          if (link) link.classList.add('is-active');
        });
      }, { rootMargin: '-40% 0px -55% 0px' });
      document.querySelectorAll('main section[id]').forEach((s) => spy.observe(s));
    }
  }

  const revealEls = document.querySelectorAll('.reveal');
  if ('IntersectionObserver' in window && !reducedMotion) {
    const io = new IntersectionObserver((entries) => {
      entries.forEach((entry) => {
        if (entry.isIntersecting) {
          entry.target.classList.add('in-view');
          io.unobserve(entry.target);
        }
      });
    }, { threshold: 0.08, rootMargin: '0px 0px -40px 0px' });
    revealEls.forEach((el) => io.observe(el));
  } else {
    revealEls.forEach((el) => el.classList.add('in-view'));
  }

  const tabs = document.querySelectorAll('.tabs .tab');
  const cases = document.querySelectorAll('.case');
  tabs.forEach((tab) => {
    tab.addEventListener('click', () => {
      const filter = tab.dataset.filter;
      tabs.forEach((t) => {
        const on = t === tab;
        t.classList.toggle('is-active', on);
        t.setAttribute('aria-pressed', on ? 'true' : 'false');
      });
      let firstShown = true;
      cases.forEach((c) => {
        const match = filter === 'all' || c.dataset.category === filter;
        c.classList.toggle('is-hidden', !match);
        c.classList.toggle('case--featured', match && firstShown && filter === 'all');
        if (match) {
          c.classList.add('in-view');
          firstShown = false;
        }
      });
    });
  });

  (function initBuilder() {
    const canvas = document.getElementById('builderGraphCanvas');
    const toggles = Array.from(document.querySelectorAll('.mod-toggle'));
    if (!canvas || !toggles.length) return;

    const daysOut = document.getElementById('bldDaysVal');
    const countOut = document.getElementById('bldCountVal');
    const applyBtn = document.getElementById('bldApplyBtn');
    const ctx = canvas.getContext('2d');

    const META = {
      web: { days: 7, color: '#8b89ff' },
      bot: { days: 4, color: '#38bdf8' },
      app: { days: 12, color: '#c084fc' },
      ai: { days: 6, color: '#a5a4ff' },
      crm: { days: 8, color: '#818cf8' },
      pay: { days: 3, color: '#60a5fa' },
      ui: { days: 4, color: '#f0abfc' },
      i18n: { days: 2, color: '#93c5fd' },
    };

    const active = new Set(['web', 'bot', 'ai', 'ui']);
    let nodes = [];
    let W = 0;
    let H = 0;
    let dragged = null;
    let visible = true;

    const label = (id) => {
      const s = BUNDLE.ui[currentLang] || {};
      return s[`bld_mod_${id}`] || id.toUpperCase();
    };

    function daysUnit(n, fallback) {
      if (currentLang === 'ru') {
        const m10 = n % 10;
        const m100 = n % 100;
        if (m10 === 1 && m100 !== 11) return 'день';
        if (m10 >= 2 && m10 <= 4 && (m100 < 12 || m100 > 14)) return 'дня';
        return 'дней';
      }
      if (currentLang === 'en') return n === 1 ? 'day' : 'days';
      return fallback || 'kun';
    }

    function halfWidth(id) {
      ctx.font = '600 12px Outfit, Onest, sans-serif';
      return (ctx.measureText(label(id)).width + 26) / 2;
    }
    const clampX = (x, id) => {
      const h = halfWidth(id) + 6;
      return Math.max(h, Math.min(W - h, x));
    };

    function layout() {
      const ids = Array.from(active);
      const cx = W / 2;
      const cy = H / 2;
      const rx = Math.min(W * 0.36, 190);
      const ry = Math.min(H * 0.36, 140);
      const prev = new Map(nodes.map((n) => [n.id, n]));
      nodes = ids.map((id, i) => {
        const a = (Math.PI * 2 * i) / Math.max(1, ids.length) - Math.PI / 2;
        const old = prev.get(id);
        const tx = clampX(cx + Math.cos(a) * rx, id);
        let ty = cy + Math.sin(a) * ry;
        if (Math.abs(tx - cx) < halfWidth(id) + 34 && Math.abs(ty - cy) < 54) {
          ty = cy + (Math.cos(a) > 0 ? -1 : 1) * 54;
        }
        return {
          id,
          x: old ? old.x : cx,
          y: old ? old.y : cy,
          tx,
          ty,
          color: META[id].color,
        };
      });

      const total = ids.reduce((sum, id) => sum + (META[id] ? META[id].days : 4), 0) || 3;
      const s = BUNDLE.ui[currentLang] || {};
      if (daysOut) daysOut.textContent = `${total} ${daysUnit(total, s.bld_days_unit)}`;
      if (countOut) countOut.textContent = String(ids.length);
    }

    function resize() {
      const r = canvas.getBoundingClientRect();
      const dpr = Math.min(window.devicePixelRatio || 1, 2);
      W = Math.max(200, r.width);
      H = Math.max(260, r.height);
      canvas.width = Math.round(W * dpr);
      canvas.height = Math.round(H * dpr);
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
      layout();
    }

    function roundRect(x, y, w, h, r) {
      ctx.beginPath();
      if (typeof ctx.roundRect === 'function') {
        ctx.roundRect(x, y, w, h, r);
        return;
      }
      ctx.moveTo(x + r, y);
      ctx.arcTo(x + w, y, x + w, y + h, r);
      ctx.arcTo(x + w, y + h, x, y + h, r);
      ctx.arcTo(x, y + h, x, y, r);
      ctx.arcTo(x, y, x + w, y, r);
      ctx.closePath();
    }

    toggles.forEach((btn) => {
      const id = btn.dataset.mod;
      const sync = () => {
        const on = active.has(id);
        btn.classList.toggle('is-selected', on);
        btn.setAttribute('aria-pressed', on ? 'true' : 'false');
      };
      sync();
      btn.addEventListener('click', () => {
        if (active.has(id)) {
          if (active.size > 1) active.delete(id);
        } else {
          active.add(id);
        }
        sync();
        layout();
      });
    });

    const pointerPos = (e) => {
      const r = canvas.getBoundingClientRect();
      return { x: e.clientX - r.left, y: e.clientY - r.top };
    };
    canvas.addEventListener('pointerdown', (e) => {
      const p = pointerPos(e);
      dragged = nodes.find((n) => Math.abs(p.x - n.x) < halfWidth(n.id) && Math.abs(p.y - n.y) < 18) || null;
      if (dragged) {
        canvas.setPointerCapture(e.pointerId);
        canvas.style.cursor = 'grabbing';
      }
    });
    canvas.addEventListener('pointermove', (e) => {
      if (!dragged) return;
      const p = pointerPos(e);
      dragged.tx = clampX(p.x, dragged.id);
      dragged.ty = Math.max(24, Math.min(H - 24, p.y));
    });
    const endDrag = () => {
      dragged = null;
      canvas.style.cursor = '';
    };
    canvas.addEventListener('pointerup', endDrag);
    canvas.addEventListener('pointercancel', endDrag);

    if (applyBtn) {
      applyBtn.addEventListener('click', () => {
        const msg = document.getElementById('fMessage');
        const srv = document.getElementById('fService');
        if (srv) srv.value = 'Custom Bundle';
        if (msg) msg.value = Array.from(active).map(label).join(', ');
        const contact = document.getElementById('contact');
        if (contact) contact.scrollIntoView({ behavior: reducedMotion ? 'auto' : 'smooth' });
        const name = document.getElementById('fName');
        if (name) setTimeout(() => name.focus({ preventScroll: true }), reducedMotion ? 0 : 600);
      });
    }

    hooks.push(layout);
    if ('ResizeObserver' in window) new ResizeObserver(resize).observe(canvas);
    else window.addEventListener('resize', resize, { passive: true });
    resize();

    if ('IntersectionObserver' in window) {
      new IntersectionObserver((entries) => {
        visible = entries.some((e) => e.isIntersecting);
      }, { rootMargin: '100px 0px' }).observe(canvas);
    }

    let t = 0;
    (function draw() {
      requestAnimationFrame(draw);
      if (!visible || document.hidden) return;
      t += reducedMotion ? 0 : 0.016;
      ctx.clearRect(0, 0, W, H);

      const cx = W / 2;
      const cy = H / 2;

      ctx.fillStyle = 'rgba(255,255,255,0.05)';
      for (let gx = 24; gx < W; gx += 28) {
        for (let gy = 24; gy < H; gy += 28) ctx.fillRect(gx, gy, 1.2, 1.2);
      }

      nodes.forEach((n, i) => {
        n.x += (n.tx - n.x) * 0.12;
        n.y += (n.ty - n.y) * 0.12;
        const mx = (cx + n.x) / 2 + Math.sin(t + i) * 10;
        const my = (cy + n.y) / 2 + Math.cos(t + i) * 10;

        ctx.strokeStyle = 'rgba(139, 137, 255, 0.32)';
        ctx.lineWidth = 1.5;
        ctx.beginPath();
        ctx.moveTo(cx, cy);
        ctx.quadraticCurveTo(mx, my, n.x, n.y);
        ctx.stroke();

        const p = (t * 0.5 + i * 0.21) % 1;
        const q = 1 - p;
        ctx.fillStyle = n.color;
        ctx.beginPath();
        ctx.arc(q * q * cx + 2 * q * p * mx + p * p * n.x, q * q * cy + 2 * q * p * my + p * p * n.y, 3, 0, Math.PI * 2);
        ctx.fill();
      });

      ctx.fillStyle = 'rgba(110, 108, 254, 0.22)';
      ctx.beginPath();
      ctx.arc(cx, cy, 40, 0, Math.PI * 2);
      ctx.fill();

      ctx.fillStyle = '#6e6cfe';
      ctx.beginPath();
      ctx.arc(cx, cy, 26, 0, Math.PI * 2);
      ctx.fill();
      ctx.strokeStyle = 'rgba(255,255,255,0.85)';
      ctx.lineWidth = 1.5;
      ctx.stroke();
      ctx.fillStyle = '#fff';
      ctx.font = '800 11px Outfit, Onest, sans-serif';
      ctx.textAlign = 'center';
      ctx.textBaseline = 'middle';
      ctx.fillText('FunDev', cx, cy);

      nodes.forEach((n) => {
        const hw = halfWidth(n.id);
        roundRect(n.x - hw, n.y - 16, hw * 2, 32, 16);
        ctx.fillStyle = 'rgba(15, 18, 36, 0.96)';
        ctx.fill();
        ctx.strokeStyle = n.color;
        ctx.lineWidth = 1.2;
        ctx.stroke();
        ctx.fillStyle = '#f3f4fa';
        ctx.font = '600 12px Outfit, Onest, sans-serif';
        ctx.fillText(label(n.id), n.x, n.y + 0.5);
      });
    })();
  })();

  (function initForm() {
    const form = document.getElementById('projectBriefForm');
    if (!form) return;
    const btn = document.getElementById('briefSubmitBtn');
    const btnLabel = btn ? btn.querySelector('[data-i18n="form_submit"]') : null;
    const feedback = document.getElementById('formFeedback');
    const required = ['name', 'contact', 'message'];

    const show = (kind, text) => {
      feedback.className = `form-feedback ${kind}`;
      feedback.textContent = text;
    };

    required.forEach((n) => {
      const el = form.elements[n];
      if (el) el.addEventListener('input', () => el.closest('.field').classList.remove('has-error'));
    });

    form.addEventListener('submit', async (e) => {
      e.preventDefault();
      const s = BUNDLE.ui[currentLang] || {};
      const payload = {
        name: form.elements.name.value.trim(),
        contact: form.elements.contact.value.trim(),
        company: form.elements.company ? form.elements.company.value.trim() : '',
        service: form.elements.service ? form.elements.service.value : '',
        message: form.elements.message.value.trim(),
        website: form.elements.website ? form.elements.website.value : '',
        lang: currentLang,
      };

      const missing = required.filter((n) => !payload[n]);
      required.forEach((n) => form.elements[n].closest('.field').classList.toggle('has-error', missing.includes(n)));
      if (missing.length) {
        show('err', s.form_error || 'Required fields missing.');
        form.elements[missing[0]].focus();
        return;
      }

      const csrf = form.querySelector('input[name="csrfmiddlewaretoken"]');
      if (btn) btn.disabled = true;
      if (btnLabel) btnLabel.textContent = s.form_sending || '…';
      feedback.className = 'form-feedback';

      try {
        const res = await fetch(form.getAttribute('action') || '/api/contact/', {
          method: 'POST',
          headers: { 'Content-Type': 'application/json', 'X-CSRFToken': csrf ? csrf.value : '' },
          body: JSON.stringify(payload),
        });
        let data = {};
        try { data = await res.json(); } catch (_) { data = {}; }
        if (res.ok && data.ok) {
          show('ok', data.message || s.form_success);
          form.reset();
          const langInput = document.getElementById('formLangInput');
          if (langInput) langInput.value = currentLang;
        } else {
          show('err', data.error || s.form_error || 'Error');
        }
      } catch (_) {
        show('err', s.form_error || 'Error');
      } finally {
        if (btn) btn.disabled = false;
        if (btnLabel) btnLabel.textContent = s.form_submit || 'Submit';
      }
    });
  })();
})();
