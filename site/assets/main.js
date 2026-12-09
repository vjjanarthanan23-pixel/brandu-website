// BrandU site script
// ==== EDIT THESE BEFORE LAUNCH ====
var BRANDU = {
  whatsapp: '919941034335', // full number with country code, digits only
  phone: '+919941034335',
  email: 'hello@brandu.co.in'
};
// ==================================

document.documentElement.classList.add('js');

// Fill contact links everywhere
document.querySelectorAll('[data-wa]').forEach(function (a) {
  var msg = a.getAttribute('data-wa') || 'Hi BrandU, I would like to know more.';
  a.href = 'https://wa.me/' + BRANDU.whatsapp + '?text=' + encodeURIComponent(msg);
  a.target = '_blank'; a.rel = 'noopener';
});
document.querySelectorAll('[data-tel]').forEach(function (a) { a.href = 'tel:' + BRANDU.phone; });
document.querySelectorAll('[data-mail]').forEach(function (a) { a.href = 'mailto:' + BRANDU.email; a.textContent = BRANDU.email; });

// Rotating hero word (extra words added by script so the H1 reads cleanly for Google and AI)
var rot = document.querySelector('.rot');
if (rot) {
  var inner = rot.querySelector('span');
  ['enquiries.', 'bookings.', 'customers.'].forEach(function (w) { var i = document.createElement('i'); i.textContent = w; i.setAttribute('aria-hidden', 'true'); inner.appendChild(i); });
  rot.classList.add('go');
}

// Scroll reveal
var srEls = document.querySelectorAll('.sr');
if ('IntersectionObserver' in window) {
  var io = new IntersectionObserver(function (entries) {
    entries.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } });
  }, { rootMargin: '0px 0px -8% 0px' });
  srEls.forEach(function (el) { io.observe(el); });
} else { srEls.forEach(function (el) { el.classList.add('in'); }); }

// 30-second score check
var checks = document.querySelectorAll('.chk');
if (checks.length) {
  var scoreEl = document.getElementById('score-num');
  var meter = document.getElementById('score-meter');
  var verdict = document.getElementById('score-verdict');
  var update = function () {
    var on = 0; checks.forEach(function (c) { if (c.getAttribute('aria-pressed') === 'true') on++; });
    var s = Math.round(on * 100 / checks.length);
    var col = s >= 80 ? '#D4FF3A' : s >= 40 ? '#FFB547' : '#FF8A6B';
    scoreEl.textContent = s; scoreEl.style.color = col;
    meter.style.width = s + '%'; meter.style.background = col;
    verdict.textContent = s >= 80 ? 'Strong. A few tweaks can still bring more enquiries.'
      : s >= 40 ? 'You are losing enquiries to competitors who show up first.'
      : 'Most customers searching for you are finding someone else.';
  };
  checks.forEach(function (c) {
    c.addEventListener('click', function () {
      c.setAttribute('aria-pressed', c.getAttribute('aria-pressed') === 'true' ? 'false' : 'true'); update();
    });
  });
  update();
}

// Audit form: save the lead in the BrandU CRM, then open WhatsApp
var form = document.getElementById('audit-form');
if (form) {
  form.addEventListener('submit', function (ev) {
    ev.preventDefault();
    var d = new FormData(form);
    var get = function (k) { return (d.get(k) || '').toString().trim(); };
    var lines = ['Hi BrandU, I would like a free website audit.'];
    [['name', 'Name'], ['business', 'Business'], ['link', 'Website / Google link'], ['service', 'Interested in'], ['phone', 'WhatsApp']].forEach(function (f) {
      var v = get(f[0]); if (v) lines.push(f[1] + ': ' + v);
    });
    // Open WhatsApp in the same tap (popup blockers need this), then save the lead in the background
    var wa = window.open('https://wa.me/' + BRANDU.whatsapp + '?text=' + encodeURIComponent(lines.join('\n')), '_blank', 'noopener');
    var payload = JSON.stringify({ name: get('name'), business: get('business'), link: get('link'), service: get('service'), phone: get('phone'), website_url: get('website_url'), source: 'website', page: location.pathname });
    var done = function () {
      var btn = form.querySelector('button[type=submit]');
      if (btn) { btn.textContent = 'Thanks! We will reply on WhatsApp soon.'; btn.disabled = true; }
      if (!wa) location.href = 'https://wa.me/' + BRANDU.whatsapp + '?text=' + encodeURIComponent(lines.join('\n'));
    };
    if (navigator.sendBeacon) { navigator.sendBeacon('/api/lead', new Blob([payload], { type: 'application/json' })); done(); }
    else fetch('/api/lead', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: payload, keepalive: true }).finally(done);
  });
}
