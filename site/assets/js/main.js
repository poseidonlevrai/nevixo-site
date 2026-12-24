/* NEVIXO — interactions (même esprit que l'outil Prospects) */
(function () {
  var root = document.documentElement;
  root.classList.remove('no-js');
  var RM = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var store = {
    get: function (k, s) { try { return (s || localStorage).getItem(k); } catch (e) { return null; } },
    set: function (k, v, s) { try { (s || localStorage).setItem(k, v); } catch (e) {} }
  };

  /* ---- Ciel : suit l'heure, ou l'ambiance choisie ---- */
  var THEMES = ['jour', 'aube', 'lagune', 'crepuscule', 'nuit'];
  function hourTheme() {
    var h = new Date().getHours();
    if (h >= 21 || h < 6) return 'nuit';
    if (h < 9) return 'aube';
    if (h >= 17) return 'crepuscule';
    return 'jour';
  }
  function setTheme(t) {
    if (t === 'jour') root.removeAttribute('data-t'); else root.setAttribute('data-t', t);
    document.querySelectorAll('.ths button').forEach(function (b) { b.setAttribute('aria-pressed', String(b.dataset.t === t)); });
  }
  var saved = store.get('nevixo-ciel');
  setTheme(THEMES.indexOf(saved) > -1 ? saved : hourTheme());
  document.querySelectorAll('.ths button').forEach(function (b) {
    b.addEventListener('click', function () { setTheme(b.dataset.t); store.set('nevixo-ciel', b.dataset.t); });
  });

  /* ---- Intro, une fois par visite ---- */
  var intro = document.getElementById('intro');
  if (intro && !RM && !store.get('nevixo-intro', sessionStorage)) {
    store.set('nevixo-intro', '1', sessionStorage);
    document.body.classList.add('intro');
    intro.classList.add('on');
    var end = function () {
      if (!intro.classList.contains('on')) return;
      intro.classList.add('out');
      document.body.classList.remove('intro');
      setTimeout(function () { intro.classList.remove('on', 'out'); }, 650);
    };
    intro.addEventListener('click', end);
    setTimeout(end, 1500);
  }

  /* ---- Navigation : pastille blanche qui glisse ---- */
  var nav = document.getElementById('nav');
  if (nav) {
    var blob = nav.querySelector('.blob');
    var cur = nav.querySelector('a.cur');
    var place = function (a) {
      if (!a || window.innerWidth <= 820) { blob.style.opacity = 0; return; }
      blob.style.opacity = 1;
      blob.style.width = a.offsetWidth + 'px';
      blob.style.transform = 'translateX(' + a.offsetLeft + 'px)';
      nav.querySelectorAll('a').forEach(function (x) { x.classList.toggle('cur', x === a); });
    };
    nav.querySelectorAll('a').forEach(function (a) {
      a.addEventListener('mouseenter', function () { place(a); });
    });
    nav.addEventListener('mouseleave', function () { place(cur); if (!cur) blob.style.opacity = 0; });
    window.addEventListener('resize', function () { place(cur); });
    if (document.fonts && document.fonts.ready) document.fonts.ready.then(function () { place(cur); }); else place(cur);
  }
  var burger = document.querySelector('.burger');
  if (burger && nav) {
    burger.addEventListener('click', function () {
      var o = burger.getAttribute('aria-expanded') === 'true';
      burger.setAttribute('aria-expanded', String(!o));
      nav.classList.toggle('open', !o);
    });
    nav.addEventListener('click', function (e) { if (e.target.tagName === 'A') { burger.setAttribute('aria-expanded', 'false'); nav.classList.remove('open'); } });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape') { burger.setAttribute('aria-expanded', 'false'); nav.classList.remove('open'); } });
  }

  /* ---- Coteaux en léger parallaxe ---- */
  var hills = document.querySelectorAll('#scene .hills');
  if (hills.length && !RM) {
    var tick = false;
    window.addEventListener('scroll', function () {
      if (tick) return; tick = true;
      requestAnimationFrame(function () {
        var y = Math.min(window.scrollY, 1400);
        hills.forEach(function (g, i) { g.style.setProperty('--py', (-y * (0.03 + i * 0.03)).toFixed(1)); });
        tick = false;
      });
    }, { passive: true });
  }

  /* ---- Chiffres qui roulent ---- */
  function roll(el, txt) {
    txt = String(txt);
    el.classList.add('roll');
    el.setAttribute('aria-label', txt);
    el.innerHTML = txt.split('').map(function (c) {
      return /\d/.test(c)
        ? '<span aria-hidden="true"><i>' + '0123456789'.split('').map(function (x) { return '<u>' + x + '</u>'; }).join('') + '</i></span>'
        : '<span aria-hidden="true">' + c + '</span>';
    }).join('');
    var set = function () {
      txt.split('').forEach(function (c, i) {
        var n = el.children[i];
        if (/\d/.test(c) && n.firstElementChild) { n.firstElementChild.style.transform = 'translateY(-' + c + 'em)'; n.firstElementChild.style.transitionDelay = (i * 70) + 'ms'; }
      });
    };
    if (RM) set(); else { void el.offsetWidth; requestAnimationFrame(set); }
  }
  document.querySelectorAll('[data-roll]').forEach(function (el) { el.textContent = el.dataset.roll; });

  /* ---- Cadran ---- */
  function dial(svg) {
    var N = 30, html = '';
    for (var i = 0; i < N; i++) {
      var a = i / N * 2 * Math.PI - Math.PI / 2, c = Math.cos(a), s = Math.sin(a);
      html += '<line x1="' + (110 + c * 86).toFixed(1) + '" y1="' + (110 + s * 86).toFixed(1) + '" x2="' + (110 + c * 104).toFixed(1) + '" y2="' + (110 + s * 104).toFixed(1) + '"/>';
    }
    svg.innerHTML = html;
    var lines = svg.querySelectorAll('line');
    lines.forEach(function (l, i) { setTimeout(function () { l.classList.add('f'); }, RM ? 0 : 300 + i * 38); });
  }

  /* ---- Apparitions au défilement ---- */
  var seen = function (el) {
    el.classList.add('in');
    el.querySelectorAll('[data-roll]').forEach(function (r) { roll(r, r.dataset.roll); });
    if (el.matches('[data-roll]')) roll(el, el.dataset.roll);
    el.querySelectorAll('.blue').forEach(function (b) { b.classList.add('shine'); });
    if (el.classList.contains('blue')) el.classList.add('shine');
    var d = el.querySelector('svg[data-dial]'); if (d) dial(d);
  };
  var items = document.querySelectorAll('.rv');
  if ('IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (en) {
      en.forEach(function (x) { if (x.isIntersecting) { seen(x.target); io.unobserve(x.target); } });
    }, { rootMargin: '0px 0px -8% 0px', threshold: 0.12 });
    items.forEach(function (el) { io.observe(el); });
  } else items.forEach(seen);

  /* ---- Rail des maquettes ---- */
  var rail = document.getElementById('rail');
  document.querySelectorAll('[data-rail]').forEach(function (b) {
    b.addEventListener('click', function () {
      if (!rail) return;
      var card = rail.firstElementChild, w = card ? card.offsetWidth + 14 : 320;
      rail.scrollBy({ left: (b.dataset.rail === 'next' ? 1 : -1) * w, behavior: RM ? 'auto' : 'smooth' });
    });
  });
  if (rail) rail.addEventListener('keydown', function (e) {
    if (e.key === 'ArrowRight') rail.scrollBy({ left: 320, behavior: 'smooth' });
    if (e.key === 'ArrowLeft') rail.scrollBy({ left: -320, behavior: 'smooth' });
  });

  /* ---- Formulaire de contact (Netlify Forms, repli e-mail) ---- */
  var form = document.getElementById('contact-form');
  if (!form) return;
  var status = document.getElementById('form-status');
  var subject = form.querySelector('[name="objet"]');
  var params = new URLSearchParams(location.search);
  if (subject && params.get('objet')) {
    Array.prototype.forEach.call(subject.options, function (o) { if (o.value === params.get('objet')) subject.value = o.value; });
  }
  var check = function (el) {
    var w = el.closest('.field') || el.closest('.consent');
    var ok = el.type === 'checkbox' ? el.checked : el.value.trim() !== '' && el.checkValidity();
    if (w) w.classList.toggle('invalid', !ok);
    return ok;
  };
  form.querySelectorAll('input,select,textarea').forEach(function (el) {
    el.addEventListener('input', function () { var w = el.closest('.field') || el.closest('.consent'); if (w && w.classList.contains('invalid')) check(el); });
  });
  form.addEventListener('submit', function (e) {
    e.preventDefault();
    status.className = 'status';
    var first = null;
    form.querySelectorAll('[required]').forEach(function (el) { if (!check(el) && !first) first = el; });
    if (first) { first.focus(); return; }
    var data = new FormData(form);
    if (data.get('bot-field')) return;
    var btn = form.querySelector('button[type="submit"]'), label = btn.innerHTML;
    btn.disabled = true; btn.textContent = 'Envoi en cours…';
    fetch('/', { method: 'POST', headers: { 'Content-Type': 'application/x-www-form-urlencoded' }, body: new URLSearchParams(data).toString() })
      .then(function (r) {
        if (!r.ok) throw new Error('HTTP ' + r.status);
        form.reset();
        status.className = 'status ok';
        status.textContent = 'Merci, votre message est bien parti. Nous vous répondons sous 48 h ouvrées.';
      })
      .catch(function () {
        status.className = 'status ko';
        status.innerHTML = 'L’envoi automatique n’a pas fonctionné. Votre messagerie va s’ouvrir avec le message pré-rempli. Sinon : <a href="mailto:nevixo.web@gmail.com">nevixo.web@gmail.com</a>.';
        var body = 'Nom : ' + data.get('nom') + '\nEmail : ' + data.get('email') + '\nTéléphone : ' + (data.get('telephone') || '-') +
          '\nCommerce : ' + (data.get('commerce') || '-') + '\nVille : ' + (data.get('ville') || '-') + '\nObjet : ' + data.get('objet') + '\n\n' + data.get('message');
        location.href = 'mailto:nevixo.web@gmail.com?subject=' + encodeURIComponent('[Site Nevixo] ' + data.get('objet')) + '&body=' + encodeURIComponent(body);
      })
      .finally(function () { btn.disabled = false; btn.innerHTML = label; status.scrollIntoView({ behavior: 'smooth', block: 'nearest' }); });
  });
})();
