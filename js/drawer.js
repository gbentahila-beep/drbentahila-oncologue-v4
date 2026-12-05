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

// Avis patients : « Lire la suite » quand le texte est coupé (carrousel mobile, hauteur uniforme)
(function () {
  function init() {
    var cartes = document.querySelectorAll('.avis');
    cartes.forEach(function (c) {
      var q = c.querySelector('blockquote');
      if (!q || c.querySelector('.avis-plus')) return;
      var b = document.createElement('button');
      b.type = 'button'; b.className = 'avis-plus'; b.hidden = true;
      b.textContent = 'Lire la suite'; b.setAttribute('aria-expanded', 'false');
      b.addEventListener('click', function () {
        var ouvert = c.classList.toggle('ouvert');
        b.textContent = ouvert ? 'Réduire' : 'Lire la suite';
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
