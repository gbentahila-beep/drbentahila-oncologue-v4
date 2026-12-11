/* drawer.js — mobile drawer toggle (open/close only).
 *
 * The accordion inside the drawer uses native <details>/<summary>.
 * The browser handles toggle automatically — no JS needed.
 *
 * We intentionally do NOT attach a click listener on `.md-section`
 * because that would call preventDefault() and block <summary> default action.
 */
(function () {
  function $(sel, r) { return (r || document).querySelector(sel); }

  window.dToggle = function () {
    var d = $('.mob-drawer'), o = $('.mob-overlay');
    if (!d || !o) return;
    var open = d.classList.toggle('open');
    o.classList.toggle('open', open);
    document.body.classList.toggle('menu-open', open);
    var b = $('.ham-btn');
    if (b) b.setAttribute('aria-expanded', open ? 'true' : 'false');
  };

  window.dClose = function () {
    var d = $('.mob-drawer'), o = $('.mob-overlay');
    if (d) d.classList.remove('open');
    if (o) o.classList.remove('open');
    document.body.classList.remove('menu-open');
    var b = $('.ham-btn');
    if (b) b.setAttribute('aria-expanded', 'false');
  };

  // ESC closes drawer
  document.addEventListener('keydown', function (e) {
    if (e.key === 'Escape' || e.keyCode === 27) window.dClose();
  });
})();

// Sommaire latéral : collant seulement s'il tient entièrement dans l'écran
(function () {
  function ajuster() {
    var a = document.querySelector('.pg-aside');
    if (!a) return;
    a.classList.remove('non-collant');
    var nav = document.querySelector('.site-nav');
    var h = nav ? nav.offsetHeight : 0;
    if (a.offsetHeight > window.innerHeight - h - 32) a.classList.add('non-collant');
  }
  window.addEventListener('load', ajuster);
  window.addEventListener('resize', ajuster);
  document.addEventListener('toggle', ajuster, true);
})();

// Avis patients : « Lire la suite » quand le texte est coupé (carrousel, hauteur uniforme)
(function () {
  function init() {
    var cartes = document.querySelectorAll('.avis');
    cartes.forEach(function (c) {
      var q = c.querySelector('blockquote');
      if (!q || c.querySelector('.avis-plus')) return;
      var b = document.createElement('button');
      b.type = 'button'; b.className = 'avis-plus'; b.hidden = true;
      var AR = document.documentElement.lang === 'ar';
      var LIRE = AR ? 'اقرأ المزيد' : 'Lire la suite', REDUIRE = AR ? 'عرض أقل' : 'Réduire';
      b.textContent = LIRE; b.setAttribute('aria-expanded', 'false');
      b.addEventListener('click', function () {
        var ouvert = c.classList.toggle('ouvert');
        b.textContent = ouvert ? REDUIRE : LIRE;
        b.setAttribute('aria-expanded', ouvert ? 'true' : 'false');
      });
      q.insertAdjacentElement('afterend', b);
    });
    verifier();
  }
  function verifier() {
    document.querySelectorAll('.avis').forEach(function (c) {
      var q = c.querySelector('blockquote'), b = c.querySelector('.avis-plus');
      if (!q || !b || c.classList.contains('ouvert')) return;
      b.hidden = q.scrollHeight <= q.clientHeight + 2;
    });
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init); else init();
  window.addEventListener('load', verifier);
  window.addEventListener('resize', verifier);
})();

// Avis patients : carrousel sur une ligne — flèches, points, et défilement automatique doux
// (pause au survol ou au focus, arrêt définitif dès que le visiteur s'en sert, rien si animations réduites).
(function () {
  var AR = document.documentElement.lang === 'ar';
  var T = AR ? { prec: 'الرأي السابق', suiv: 'الرأي التالي', aller: 'الانتقال إلى الرأي ', zone: 'آراء المرضى' }
             : { prec: 'Avis précédent', suiv: 'Avis suivant', aller: "Aller à l'avis ", zone: 'Avis patients' };
  var FL = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>';
  var REDUIT = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var DELAI = 6000;

  function bouton(lib, cls) {
    var b = document.createElement('button');
    b.type = 'button'; b.className = cls; b.setAttribute('aria-label', lib); b.innerHTML = FL;
    return b;
  }

  function carrousel(g) {
    var cartes = Array.prototype.filter.call(g.children, function (e) { return e.classList.contains('avis'); });
    if (cartes.length < 2) return;
    g.setAttribute('tabindex', '0'); g.setAttribute('role', 'region'); g.setAttribute('aria-label', T.zone);
    var nav = document.createElement('div'); nav.className = 'avis-nav';
    var pts = document.createElement('div'); pts.className = 'avis-points';
    var fl = document.createElement('div'); fl.className = 'avis-fl';
    var bp = bouton(T.prec, 'avis-prec'), bs = bouton(T.suiv, 'avis-suiv');
    fl.appendChild(bp); fl.appendChild(bs); nav.appendChild(pts); nav.appendChild(fl);
    g.insertAdjacentElement('afterend', nav);

    function rtl() { return getComputedStyle(g).direction === 'rtl'; }
    function pas() { return cartes[0].getBoundingClientRect().width + (parseFloat(getComputedStyle(g).columnGap) || 0); }
    function max() { return Math.max(0, g.scrollWidth - g.clientWidth); }
    function pos() { return Math.min(max(), Math.abs(g.scrollLeft)); }
    function nb() { return max() <= 2 ? 1 : Math.ceil((max() - 2) / pas()) + 1; }
    function index() { return pos() >= max() - 2 ? nb() - 1 : Math.round(pos() / pas()); }
    function aller(i) {
      var x = Math.max(0, Math.min(max(), i * pas()));
      g.scrollTo({ left: rtl() ? -x : x, behavior: REDUIT ? 'auto' : 'smooth' });
    }
    function points() {
      var n = nb();
      nav.hidden = n < 2;
      if (pts.children.length === n) return;
      pts.innerHTML = '';
      for (var i = 0; i < n; i++) {
        var d = document.createElement('button');
        d.type = 'button'; d.setAttribute('aria-label', T.aller + (i + 1));
        d.addEventListener('click', (function (k) { return function () { arreter(); aller(k); }; })(i));
        pts.appendChild(d);
      }
    }
    function maj() {
      var i = index(), n = nb();
      Array.prototype.forEach.call(pts.children, function (d, k) { d.setAttribute('aria-current', k === i ? 'true' : 'false'); });
      bp.disabled = i <= 0; bs.disabled = i >= n - 1;
    }
    bp.addEventListener('click', function () { arreter(); aller(index() - 1); });
    bs.addEventListener('click', function () { arreter(); aller(index() + 1); });
    var f = 0;
    g.addEventListener('scroll', function () { if (!f) f = requestAnimationFrame(function () { f = 0; maj(); }); }, { passive: true });
    window.addEventListener('resize', function () { points(); maj(); });
    window.addEventListener('load', function () { points(); maj(); });
    points(); maj();

    // Défilement automatique
    if (REDUIT) return;
    var minuterie = null, pause = false, visible = false, fini = false;
    function arreter() { fini = true; clearInterval(minuterie); }
    function tic() {
      if (fini || pause || !visible || document.hidden || nb() < 2) return;
      var i = index();
      aller(i >= nb() - 1 ? 0 : i + 1);
    }
    [g, nav].forEach(function (e) {
      e.addEventListener('mouseenter', function () { pause = true; });
      e.addEventListener('mouseleave', function () { pause = false; });
      e.addEventListener('focusin', function () { pause = true; });
      e.addEventListener('focusout', function () { pause = false; });
    });
    ['pointerdown', 'touchstart', 'keydown'].forEach(function (t) { g.addEventListener(t, arreter, { passive: true }); });
    g.addEventListener('wheel', function (e) { if (Math.abs(e.deltaX) > Math.abs(e.deltaY)) arreter(); }, { passive: true });
    if ('IntersectionObserver' in window) {
      new IntersectionObserver(function (en) { visible = en[0].isIntersecting; }, { threshold: 0.5 }).observe(g);
    } else { visible = true; }
    minuterie = setInterval(tic, DELAI);
  }

  function init() { document.querySelectorAll('.avis-grid').forEach(carrousel); }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init); else init();
})();

// Animations légères : les blocs apparaissent en fondu (légère montée) quand ils entrent dans l'écran.
// Rien ne bouge pour les visiteurs qui ont réduit les animations, ni pour ce qui est déjà visible au chargement.
// Une fois l'apparition terminée, l'élément retrouve ses transitions habituelles (survol des cartes).
(function () {
  if (!('IntersectionObserver' in window)) return;
  if (window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  var SOLOS = '.sec-tete,.pq-photo,.trt-photo,.citation,.bande,.pg-main .blk,.pnrow,.related-h,.ct-form,.ct-faq';
  var GROUPES = '.g3,.g4,.k-grid,.trt-liste,.avis-grid,.guides,.lieux,.faits,.etapes,.subtype-grid,.related-grid,.rdv2-grid,.ct-side';

  function init() {
    var cibles = [];
    document.querySelectorAll(SOLOS).forEach(function (e) { cibles.push({ obs: e, els: [e] }); });
    document.querySelectorAll(GROUPES).forEach(function (g) {
      var enfants = Array.prototype.slice.call(g.children);
      enfants.forEach(function (c, i) { c.style.transitionDelay = Math.min(i, 5) * 70 + 'ms'; });
      cibles.push({ obs: g, els: enfants });
    });
    if (!cibles.length) return;

    function fin(e) {
      if (e.target !== e.currentTarget || e.propertyName !== 'opacity') return;
      var el = e.currentTarget;
      el.classList.remove('reveal', 'vu');
      el.style.transitionDelay = '';
      el.removeEventListener('transitionend', fin);
    }
    var parElement = new Map();
    var io = new IntersectionObserver(function (entrees) {
      entrees.forEach(function (en) {
        if (!en.isIntersecting) return;
        (parElement.get(en.target) || []).forEach(function (el) { el.classList.add('vu'); });
        io.unobserve(en.target);
      });
    }, { rootMargin: '0px 0px -8% 0px' });

    var h = window.innerHeight;
    document.documentElement.classList.add('anim');
    cibles.forEach(function (c) {
      var visible = c.obs.getBoundingClientRect().top < h;
      c.els.forEach(function (el) {
        if (visible) { el.style.transitionDelay = ''; return; } // déjà à l'écran : pas d'animation
        el.classList.add('reveal');
        el.addEventListener('transitionend', fin);
      });
      if (!visible) { parElement.set(c.obs, c.els); io.observe(c.obs); }
    });
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init); else init();
})();
