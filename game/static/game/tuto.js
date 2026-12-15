/* MaxQuiz : tutoriels intégrés (visites guidées).
   Données : <script id="mqTutos" type="application/json"> (game/tutoriels.py).
   - s'ouvre seul à la première visite d'une page et à chaque nouvelle version ;
   - bouton « ? » pour le revoir ; ?tuto=<identifiant> dans l'adresse pour le lancer ;
   - ce qui a été vu est gardé sur le serveur (compte) et dans le navigateur. */
(function () {
  var src = document.getElementById('mqTutos');
  if (!src) return;
  var D;
  try { D = JSON.parse(src.textContent); } catch (e) { return; }
  var tutos = (D && D.tutos) || [];
  if (!tutos.length) return;

  var LS = 'mqTuto:';
  function vuLocal(slug) { try { return +localStorage.getItem(LS + slug) || 0; } catch (e) { return 0; } }
  function noterLocal(slug, v) { try { localStorage.setItem(LS + slug, String(v)); } catch (e) {} }
  function noterServeur(slug) {
    if (!D.serveur || !window.fetch) return;
    try {
      fetch(D.url, {method: 'POST', credentials: 'same-origin', keepalive: true,
        headers: {'Content-Type': 'application/json', 'X-CSRFToken': D.csrf},
        body: JSON.stringify({slug: slug})}).catch(function () {});
    } catch (e) {}
  }

  function trouver(sel) {
    if (!sel) return null;
    var n;
    try { n = document.querySelector(sel); } catch (e) { return null; }
    if (!n) return null;
    var r = n.getBoundingClientRect();
    if (!r.width && !r.height) return null;           // élément masqué
    return n;
  }

  var ui = null, tuto = null, etapes = [], idx = 0, cible = null, precedentFocus = null;

  function el(tag, cls, html) {
    var n = document.createElement(tag);
    if (cls) n.className = cls;
    if (html != null) n.innerHTML = html;
    return n;
  }
  function esc(s) {
    return String(s || '').replace(/[&<>"']/g, function (c) {
      return {'&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;'}[c];
    });
  }

  function construire() {
    ui = {};
    ui.voile = el('div', 'mqt-voile');
    ui.spot = el('div', 'mqt-spot');
    ui.bulle = el('div', 'mqt-bulle');
    ui.bulle.setAttribute('role', 'dialog');
    ui.bulle.setAttribute('aria-modal', 'true');
    ui.bulle.setAttribute('aria-labelledby', 'mqtTitre');
    ui.bulle.tabIndex = -1;
    document.body.appendChild(ui.voile);
    document.body.appendChild(ui.spot);
    document.body.appendChild(ui.bulle);
    ui.voile.addEventListener('click', function () { suivant(); });
    window.addEventListener('resize', placer);
    window.addEventListener('scroll', placer, {passive: true});
    document.addEventListener('keydown', clavier);
  }
  function detruire() {
    if (!ui) return;
    window.removeEventListener('resize', placer);
    window.removeEventListener('scroll', placer);
    document.removeEventListener('keydown', clavier);
    [ui.voile, ui.spot, ui.bulle].forEach(function (n) { if (n.parentNode) n.parentNode.removeChild(n); });
    ui = null;
    document.documentElement.classList.remove('mqt-ouvert');
    if (precedentFocus && precedentFocus.focus) { try { precedentFocus.focus(); } catch (e) {} }
  }
  function clavier(e) {
    if (e.key === 'Escape') { e.preventDefault(); terminer(); }
    else if (e.key === 'ArrowRight') { e.preventDefault(); suivant(); }
    else if (e.key === 'ArrowLeft') { e.preventDefault(); precedent(); }
  }

  function demarrer(t) {
    if (!t) return;
    if (ui) detruire();
    tuto = t;
    // Étapes jouables maintenant : sans cible, ou dont la cible est sur la page.
    etapes = (t.etapes || []).filter(function (s) { return !s.cible || trouver(s.cible); });
    if (!etapes.length) return;
    precedentFocus = document.activeElement;
    construire();
    document.documentElement.classList.add('mqt-ouvert');
    afficher(0);
  }

  function afficher(i) {
    idx = i;
    var s = etapes[idx];
    cible = s.cible ? trouver(s.cible) : null;
    var dernier = idx === etapes.length - 1;
    ui.bulle.innerHTML =
      '<p class="mqt-compte">' + esc(tuto.titre) + ' · ' + (idx + 1) + '/' + etapes.length + '</p>' +
      '<h2 id="mqtTitre" class="mqt-titre">' + esc(s.titre) + '</h2>' +
      (s.image ? '<img class="mqt-img" alt="" src="' + esc(s.image) + '">' : '') +
      '<p class="mqt-texte">' + esc(s.texte).replace(/\n/g, '<br>') + '</p>' +
      '<div class="mqt-actions">' +
        (dernier ? '' : '<button type="button" class="mqt-passer">Passer</button>') +
        (idx ? '<button type="button" class="mqt-prec" aria-label="Étape précédente">‹</button>' : '') +
        '<button type="button" class="mqt-suiv">' + (dernier ? 'J\'ai compris' : 'Suivant ›') + '</button>' +
      '</div>';
    var b = ui.bulle;
    var p = b.querySelector('.mqt-passer'); if (p) p.onclick = terminer;
    var pr = b.querySelector('.mqt-prec'); if (pr) pr.onclick = precedent;
    b.querySelector('.mqt-suiv').onclick = suivant;
    var img = b.querySelector('.mqt-img'); if (img) img.onload = placer;
    if (cible) {
      try { cible.scrollIntoView({block: 'center', behavior: 'smooth'}); } catch (e) { cible.scrollIntoView(); }
      setTimeout(placer, 320);
    }
    placer();
    setTimeout(function () { var bt = b.querySelector('.mqt-suiv'); if (bt) bt.focus(); }, 30);
  }

  function placer() {
    if (!ui) return;
    var b = ui.bulle, W = window.innerWidth, H = window.innerHeight, mobile = W < 640;
    b.style.top = b.style.bottom = b.style.left = b.style.right = '';
    b.classList.toggle('mqt-mobile', mobile);
    if (!cible) {
      ui.spot.style.display = 'none';
      ui.voile.classList.add('mqt-sombre');
      b.classList.add('mqt-centre');
      return;
    }
    ui.voile.classList.remove('mqt-sombre');
    b.classList.remove('mqt-centre');
    var r = cible.getBoundingClientRect(), pad = 6;
    var sp = ui.spot.style;
    sp.display = 'block';
    sp.left = (r.left - pad) + 'px'; sp.top = (r.top - pad) + 'px';
    sp.width = (r.width + 2 * pad) + 'px'; sp.height = (r.height + 2 * pad) + 'px';
    var bh = b.offsetHeight, bw = b.offsetWidth;
    if (mobile) {
      // Bulle pleine largeur, du côté où il reste de la place.
      var enBas = (r.top + r.height / 2) < H / 2;
      if (enBas) b.style.bottom = 'calc(14px + env(safe-area-inset-bottom))';
      else b.style.top = '14px';
      return;
    }
    var top = r.bottom + 14;
    if (top + bh > H - 10) top = r.top - bh - 14;
    if (top < 10) top = Math.max(10, H - bh - 10);
    var left = Math.min(Math.max(10, r.left), W - bw - 10);
    b.style.top = top + 'px';
    b.style.left = left + 'px';
  }

  function suivant() { if (idx < etapes.length - 1) afficher(idx + 1); else terminer(); }
  function precedent() { if (idx > 0) afficher(idx - 1); }
  function terminer() {
    if (tuto) { noterLocal(tuto.slug, tuto.version); noterServeur(tuto.slug); }
    tuto = null;
    detruire();
  }

  // Bouton « ? » : revoir le guide de cette page.
  function boutonAide() {
    var bt = el('button', 'mqt-aide', '?');
    bt.type = 'button';
    bt.setAttribute('aria-label', 'Revoir le guide de cette page');
    bt.title = 'Revoir le guide';
    bt.onclick = function () {
      if (tutos.length === 1) { demarrer(tutos[0]); return; }
      var menu = document.querySelector('.mqt-menu');
      if (menu) { menu.parentNode.removeChild(menu); return; }
      menu = el('div', 'mqt-menu');
      menu.setAttribute('role', 'menu');
      tutos.forEach(function (t) {
        var it = el('button', '', esc(t.titre));
        it.type = 'button';
        it.setAttribute('role', 'menuitem');
        it.onclick = function () { menu.parentNode.removeChild(menu); demarrer(t); };
        menu.appendChild(it);
      });
      document.body.appendChild(menu);
      var f = menu.querySelector('button'); if (f) f.focus();
    };
    document.body.appendChild(bt);
  }

  function lancementAuto() {
    var demande = null;
    try { demande = new URLSearchParams(location.search).get('tuto'); } catch (e) {}
    if (demande) {
      for (var i = 0; i < tutos.length; i++) if (tutos[i].slug === demande) { demarrer(tutos[i]); return; }
    }
    for (var j = 0; j < tutos.length; j++) {
      var t = tutos[j];
      if (!t.auto) continue;
      if (vuLocal(t.slug) >= t.version) { noterServeur(t.slug); continue; }   // vu hors ligne : on synchronise
      demarrer(t);
      return;
    }
  }

  window.mqTuto = {
    demarrer: function (slug) { for (var i = 0; i < tutos.length; i++) if (tutos[i].slug === slug) demarrer(tutos[i]); }
  };

  function init() {
    boutonAide();
    setTimeout(lancementAuto, 700);
  }
  if (document.readyState === 'complete') init();
  else window.addEventListener('load', init);
})();
