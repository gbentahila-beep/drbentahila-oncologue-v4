/* Cookie consent banner — Dr Rita Bentahila
 * Vanilla JS, no dependencies, RGPD/CNDP/loi 09-08 compliant.
 *
 * - Blocks Google Analytics until explicit consent
 * - Stores user choice in localStorage (1 year)
 * - Bilingual FR/AR (auto-detect from <html lang> / dir)
 * - Replace GA_ID below with your real Google Analytics 4 measurement ID
 */
(function(){
  'use strict';

  var GA_ID = 'G-0096NH4V9S'; // Google Analytics 4 — Dr Rita Bentahila
  var STORAGE_KEY = 'cookie-consent-v1';
  var EXPIRY_MS = 365 * 24 * 60 * 60 * 1000; // 1 year

  var isRTL = (document.documentElement.getAttribute('dir') === 'rtl') ||
              (document.documentElement.getAttribute('lang') || '').toLowerCase().startsWith('ar');

  var L = isRTL ? {
    title: 'احترامًا لخصوصيتك',
    body: 'يستخدم هذا الموقع ملفات تعريف الارتباط الإحصائية (Google Analytics) لقياس عدد الزيارات وتحسين تجربتك. لن نحفظ أي بيانات صحية. توافقك ضروري وقابل للسحب في أي وقت.',
    accept: 'قبول الكل',
    reject: 'رفض',
    learn: 'سياسة الكوكيز',
    privacy: 'سياسة الخصوصية',
    policyHref: 'ar-politique-cookies.html',
    privacyHref: 'ar-politique-confidentialite.html'
  } : {
    title: 'Respect de votre vie privée',
    body: 'Ce site utilise des cookies de mesure d\'audience (Google Analytics) pour comprendre la fréquentation et améliorer votre expérience. Aucune donnée de santé n\'est collectée. Votre consentement est libre et révocable à tout moment.',
    accept: 'Tout accepter',
    reject: 'Refuser',
    learn: 'Politique cookies',
    privacy: 'Confidentialité',
    policyHref: 'politique-cookies.html',
    privacyHref: 'politique-confidentialite.html'
  };

  function read(){
    try{
      var raw = localStorage.getItem(STORAGE_KEY);
      if(!raw) return null;
      var p = JSON.parse(raw);
      if(!p || !p.t) return null;
      if(Date.now() - p.t > EXPIRY_MS) return null;
      return p.choice; // 'accepted' | 'rejected'
    }catch(e){ return null; }
  }
  function write(choice){
    try{
      localStorage.setItem(STORAGE_KEY, JSON.stringify({choice: choice, t: Date.now()}));
    }catch(e){}
  }

  function loadGA(){
    if(window.__gaLoaded || !GA_ID || GA_ID.indexOf('XXXX') !== -1) return;
    window.__gaLoaded = true;
    var s = document.createElement('script');
    s.async = true;
    s.src = 'https://www.googletagmanager.com/gtag/js?id=' + GA_ID;
    document.head.appendChild(s);
    window.dataLayer = window.dataLayer || [];
    window.gtag = function(){ window.dataLayer.push(arguments); };
    window.gtag('js', new Date());
    window.gtag('config', GA_ID, {
      anonymize_ip: true,
      allow_google_signals: false,
      allow_ad_personalization_signals: false
    });
  }

  function injectStyles(){
    if(document.getElementById('cc-style')) return;
    var css = '\
.cc-bar{position:fixed;bottom:0;left:0;right:0;background:#002B5C;color:#fff;padding:1rem 1.2rem;box-shadow:0 -8px 24px rgba(0,0,0,.25);z-index:10000;font-family:inherit;font-size:.85rem;line-height:1.55;display:flex;flex-wrap:wrap;gap:.9rem 1.5rem;align-items:center;justify-content:space-between;}\
.cc-bar[dir="rtl"]{text-align:right;}\
.cc-txt{flex:1 1 360px;min-width:260px;}\
.cc-t{font-weight:700;font-size:.95rem;margin-bottom:.25rem;color:#fff;}\
.cc-b{color:rgba(255,255,255,.85);font-size:.82rem;}\
.cc-b a{color:#00A3E0;text-decoration:underline;}\
.cc-b a:hover{color:#fff;}\
.cc-actions{display:flex;gap:.55rem;flex-wrap:wrap;flex-shrink:0;}\
.cc-btn{padding:.6rem 1.15rem;border:none;font-weight:700;font-size:.82rem;cursor:pointer;border-radius:4px;font-family:inherit;letter-spacing:.02em;transition:opacity .15s,transform .12s;}\
.cc-btn:active{transform:scale(.97);}\
.cc-accept{background:#00A3E0;color:#fff;}\
.cc-accept:hover{background:#0080CC;}\
.cc-reject{background:rgba(255,255,255,.14);color:#fff;border:1px solid rgba(255,255,255,.28);}\
.cc-reject:hover{background:rgba(255,255,255,.22);}\
@media(max-width:640px){.cc-bar{flex-direction:column;align-items:stretch;padding:.95rem 1rem;}.cc-actions{justify-content:stretch;}.cc-btn{flex:1;}}\
';
    var st = document.createElement('style');
    st.id = 'cc-style';
    st.appendChild(document.createTextNode(css));
    document.head.appendChild(st);
  }

  function show(){
    if(document.getElementById('cc-bar')) return;
    injectStyles();
    var bar = document.createElement('div');
    bar.id = 'cc-bar';
    bar.className = 'cc-bar';
    if(isRTL) bar.setAttribute('dir','rtl');
    bar.setAttribute('role','dialog');
    bar.setAttribute('aria-live','polite');
    bar.setAttribute('aria-label', L.title);
    bar.innerHTML =
      '<div class="cc-txt">' +
        '<div class="cc-t">' + L.title + '</div>' +
        '<div class="cc-b">' + L.body + ' ' +
          '<a href="' + L.policyHref + '">' + L.learn + '</a> · ' +
          '<a href="' + L.privacyHref + '">' + L.privacy + '</a>' +
        '</div>' +
      '</div>' +
      '<div class="cc-actions">' +
        '<button type="button" class="cc-btn cc-reject" id="cc-reject">' + L.reject + '</button>' +
        '<button type="button" class="cc-btn cc-accept" id="cc-accept">' + L.accept + '</button>' +
      '</div>';
    document.body.appendChild(bar);

    document.getElementById('cc-accept').addEventListener('click', function(){
      write('accepted');
      loadGA();
      bar.remove();
    });
    document.getElementById('cc-reject').addEventListener('click', function(){
      write('rejected');
      bar.remove();
    });
  }

  // Boot
  function boot(){
    var choice = read();
    if(choice === 'accepted'){ loadGA(); return; }
    if(choice === 'rejected'){ return; }
    show();
  }
  if(document.readyState === 'loading'){
    document.addEventListener('DOMContentLoaded', boot);
  }else{
    boot();
  }

  // Expose a tiny API so a "Manage cookies" link can re-open the banner
  window.openCookieConsent = function(){
    try{ localStorage.removeItem(STORAGE_KEY); }catch(e){}
    var b = document.getElementById('cc-bar'); if(b) b.remove();
    show();
  };
})();
