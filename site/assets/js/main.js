/* NEVIXO — interactions */
(function () {
  document.documentElement.classList.remove('no-js');

  // En-tête : bordure au scroll
  var header = document.querySelector('.site-header');
  var onScroll = function () { header && header.classList.toggle('scrolled', window.scrollY > 8); };
  onScroll();
  window.addEventListener('scroll', onScroll, { passive: true });

  // Menu mobile
  var burger = document.querySelector('.burger');
  var links = document.getElementById('nav-links');
  if (burger && links) {
    burger.addEventListener('click', function () {
      var open = burger.getAttribute('aria-expanded') === 'true';
      burger.setAttribute('aria-expanded', String(!open));
      links.classList.toggle('open', !open);
    });
    links.addEventListener('click', function (e) {
      if (e.target.tagName === 'A') { burger.setAttribute('aria-expanded', 'false'); links.classList.remove('open'); }
    });
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape') { burger.setAttribute('aria-expanded', 'false'); links.classList.remove('open'); }
    });
  }

  // Apparitions au scroll
  var items = document.querySelectorAll('.reveal');
  if ('IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) { if (en.isIntersecting) { en.target.classList.add('in'); io.unobserve(en.target); } });
    }, { rootMargin: '0px 0px -8% 0px', threshold: 0.08 });
    items.forEach(function (el) { io.observe(el); });
  } else { items.forEach(function (el) { el.classList.add('in'); }); }

  // Formulaire de contact
  var form = document.getElementById('contact-form');
  if (!form) return;
  var status = document.getElementById('form-status');
  var subject = form.querySelector('[name="objet"]');
  var params = new URLSearchParams(location.search);
  if (subject && params.get('objet')) {
    var wanted = params.get('objet');
    Array.prototype.forEach.call(subject.options, function (o) { if (o.value === wanted) subject.value = wanted; });
  }

  function validate() {
    var ok = true;
    form.querySelectorAll('[required]').forEach(function (el) {
      var wrap = el.closest('.field') || el.closest('.consent');
      var valid = el.type === 'checkbox' ? el.checked : el.value.trim() !== '' && el.checkValidity();
      if (wrap) wrap.classList.toggle('invalid', !valid);
      if (!valid && ok) { el.focus(); ok = false; }
    });
    return ok;
  }
  form.querySelectorAll('input,select,textarea').forEach(function (el) {
    el.addEventListener('input', function () {
      var wrap = el.closest('.field') || el.closest('.consent');
      if (wrap && wrap.classList.contains('invalid')) {
        var valid = el.type === 'checkbox' ? el.checked : el.value.trim() !== '' && el.checkValidity();
        wrap.classList.toggle('invalid', !valid);
      }
    });
  });

  function mailtoFallback(data) {
    var body = 'Nom : ' + data.get('nom') + '\nEmail : ' + data.get('email') +
      '\nTéléphone : ' + (data.get('telephone') || '-') + '\nCommerce : ' + (data.get('commerce') || '-') +
      '\nVille : ' + (data.get('ville') || '-') + '\nObjet : ' + data.get('objet') + '\n\n' + data.get('message');
    location.href = 'mailto:nevixo.web@gmail.com?subject=' + encodeURIComponent('[Site Nevixo] ' + data.get('objet')) +
      '&body=' + encodeURIComponent(body);
  }

  form.addEventListener('submit', function (e) {
    e.preventDefault();
    status.className = 'form-status';
    if (!validate()) return;
    var data = new FormData(form);
    if (data.get('bot-field')) return; // anti-spam
    var btn = form.querySelector('button[type="submit"]');
    btn.disabled = true; var label = btn.innerHTML; btn.textContent = 'Envoi en cours…';

    fetch('/', {
      method: 'POST',
      headers: { 'Content-Type': 'application/x-www-form-urlencoded' },
      body: new URLSearchParams(data).toString()
    }).then(function (r) {
      if (!r.ok) throw new Error('HTTP ' + r.status);
      form.reset();
      status.className = 'form-status ok';
      status.textContent = 'Merci, votre message est bien parti. Je vous réponds sous 48 h ouvrées — Thomas.';
    }).catch(function () {
      status.className = 'form-status ko';
      status.innerHTML = 'L’envoi automatique n’a pas fonctionné. Votre messagerie va s’ouvrir avec le message pré-rempli. Sinon : <a href="mailto:nevixo.web@gmail.com">nevixo.web@gmail.com</a> ou 06 49 58 18 55.';
      mailtoFallback(data);
    }).finally(function () { btn.disabled = false; btn.innerHTML = label; status.scrollIntoView({ behavior: 'smooth', block: 'nearest' }); });
  });
})();
