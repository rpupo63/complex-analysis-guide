(function(){
  var NOTE = __NOTE__;
  var STACK_KEY = 'guide-back-stack';
  var RETURN_KEY = 'guide-return';
  var PAGE = (document.body && document.body.getAttribute('data-page')) || '';
  var MULTI = !!PAGE; // multi-page published site; monolith keeps bare # links
  var stack = [];
  try { stack = JSON.parse(sessionStorage.getItem(STACK_KEY) || '[]'); } catch (_) { stack = []; }
  var btn = document.getElementById('backbtn');
  var lbl = btn.querySelector('.lbl');
  var cnt = btn.querySelector('.cnt');
  var tip = document.getElementById('tip');
  var mq = function(q){ return window.matchMedia ? window.matchMedia(q).matches : false; };
  var reduce = mq('(prefers-reduced-motion: reduce)');
  var canHover = mq('(hover: hover) and (pointer: fine)');
  var showT = null, hideT = null, cur = null;

  function ntKey(el){
    var c = el.getAttribute && el.getAttribute('class');
    var m = c && c.match(/ntn-(\w+)/);
    return m ? m[1] : null;
  }
  function trigger(el){
    if (!el || !el.closest || tip.contains(el)) return null;
    return el.closest('[class*="ntn-"], a.ir, a.x');
  }
  function anchorEl(el){
    // SVG pieces cannot be scrolled to or flashed nicely; use their formula
    return (el.closest && el.closest('mjx-container')) || el;
  }
  function whereOf(el){
    var apx = el.closest('.apx');
    if (apx) return 'Appendix ' + apx.querySelector('.apx-n').textContent;
    var sec = el.closest('section');
    var s = sec && sec.querySelector('.eyebrow') ? sec.querySelector('.eyebrow').textContent : 'the introduction';
    var env = el.closest('.env[data-label]');
    if (!env){
      var pr = el.closest('.proof');
      if (pr){
        var p = pr.previousElementSibling;
        while (p && !(p.matches && p.matches('.env[data-label]'))) p = p.previousElementSibling;
        env = p;
      }
    }
    return s + (env ? ' · ' + env.getAttribute('data-label') : '');
  }
  function saveStack(){
    try { sessionStorage.setItem(STACK_KEY, JSON.stringify(stack.slice(-40))); } catch (_){}
  }
  function parseHref(href){
    if (!href) return null;
    var i = href.indexOf('#');
    var hash = i >= 0 ? href.slice(i + 1) : '';
    var path = i >= 0 ? href.slice(0, i) : href;
    if (!path || path === PAGE) path = '';
    // Absolute same-directory links: "L6.html" or "./L6.html"
    if (path.indexOf('/') >= 0){
      path = path.split('/').pop();
    }
    return {page: path, id: hash};
  }
  function fullUrl(page, id){
    var base = page || PAGE || 'index.html';
    return base + (id ? '#' + id : '');
  }

  // ---------- jumping and going back ----------
  function flash(el){
    el.classList.remove('flash'); void el.offsetWidth; el.classList.add('flash');
  }
  function go(el){
    // Off-screen sections are not laid out (content-visibility), so a long smooth scroll aims at a
    // position that moves while it runs. Jump far targets instantly, then re-aim once laid out.
    var near = Math.abs(el.getBoundingClientRect().top) < 2 * innerHeight;
    el.scrollIntoView({behavior: reduce || !near ? 'auto' : 'smooth', block: 'center'});
    if (!near) requestAnimationFrame(function(){ requestAnimationFrame(function(){
      el.scrollIntoView({block: 'center'});
    }); });
    flash(el);
  }
  function update(){
    if (!stack.length){ btn.hidden = true; return; }
    btn.hidden = false;
    lbl.textContent = 'Back to ' + stack[stack.length-1].label;
    cnt.textContent = stack.length > 1 ? '(' + stack.length + ')' : '';
  }
  // Remember the exact link that was clicked: its nearest element with an id, which of the
  // same-tag elements inside that host it is, and where it sat on screen.
  function pushReturn(fromEl, label){
    var el = anchorEl(fromEl);
    // No id'd ancestor (most hub links): locate the link within the whole page.
    var host = el && (el.id ? el : ((el.closest && el.closest('[id]')) || document.body));
    var id = (host && host !== document.body && host.id) || '';
    var tag = '', n = -1, top = null;
    if (el && host){
      if (host !== el){
        tag = el.tagName.toLowerCase();
        n = sameTag(host, tag).indexOf(el);
      }
      top = el.getBoundingClientRect().top;
    }
    stack.push({page: PAGE, id: id, tag: tag, n: n, top: top, label: label, y: window.scrollY || 0});
    saveStack();
  }
  function spotOf(s){
    var host = s.id ? document.getElementById(s.id) : (s.tag ? document.body : null);
    if (!host) return null;
    if (!s.tag || s.n < 0) return host;
    return sameTag(host, s.tag)[s.n] || host;
  }
  // Same-tag elements under host, skipping the tooltip (its contents change from visit to visit).
  function sameTag(host, tag){
    return Array.prototype.filter.call(host.querySelectorAll(tag), function(x){ return !tip.contains(x); });
  }
  // Scroll so the clicked link is back where it was on screen, then flash it.
  function restore(s){
    var el = spotOf(s);
    if (!el){ if (typeof s.y === 'number') window.scrollTo(0, s.y); return; }
    var want = (typeof s.top === 'number' && s.top >= 0 && s.top < innerHeight - 20) ? s.top : innerHeight / 3;
    var aim = function(behavior){
      window.scrollBy({top: el.getBoundingClientRect().top - want, behavior: behavior});
    };
    var near = Math.abs(el.getBoundingClientRect().top) < 2 * innerHeight;
    if (near) aim(reduce ? 'auto' : 'smooth');
    else {
      // Off-screen sections are not laid out yet: jump, let them lay out, then re-aim.
      aim('auto');
      requestAnimationFrame(function(){ requestAnimationFrame(function(){ aim('auto'); }); });
    }
    flash(el);
    try { el.focus({preventScroll:true}); } catch(_){}
  }
  function jumpLocal(target, fromEl, label){
    hideTip(true);
    pushReturn(fromEl, label);
    go(target); update();
  }
  function jumpRemote(page, id, fromEl, label){
    hideTip(true);
    pushReturn(fromEl, label);
    update();
    location.href = fullUrl(page, id);
  }
  btn.querySelector('.back').addEventListener('click', function(){
    var s = stack.pop();
    saveStack();
    update();
    if (!s) return;
    if (s.page && s.page !== PAGE){
      try { sessionStorage.setItem(RETURN_KEY, JSON.stringify(s)); } catch(_){}
      location.href = fullUrl(s.page, s.id);
      return;
    }
    restore(s);
  });
  btn.querySelector('.dismiss').addEventListener('click', function(){
    stack.length = 0;
    saveStack();
    update();
  });
  update();

  // Hash on load. A return from another page restores the exact clicked spot.
  var ret = null;
  try { ret = JSON.parse(sessionStorage.getItem(RETURN_KEY) || 'null'); sessionStorage.removeItem(RETURN_KEY); } catch(_){}
  if (ret && ret.page === PAGE && location.hash.slice(1) === (ret.id || '')){
    requestAnimationFrame(function(){ restore(ret); });
  } else if (location.hash.length > 1){
    var start = document.getElementById(location.hash.slice(1));
    if (start) requestAnimationFrame(function(){ go(start); });
  }

  // ---------- tooltip ----------
  function esc(t){ return String(t).replace(/[&<>"]/g, function(c){ return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]; }); }
  function stripIds(node){
    if (node.removeAttribute){ node.removeAttribute('id'); }
    var all = node.querySelectorAll ? node.querySelectorAll('[id]') : [];
    for (var i = 0; i < all.length; i++) all[i].removeAttribute('id');
    return node;
  }
  function fill(trg){
    tip.innerHTML = '';
    var key = ntKey(trg);
    if (key && NOTE[key]){
      var n = NOTE[key];
      var href = '#' + n.t;
      if (MULTI && n.tp && n.tp !== PAGE) href = n.tp + '#' + n.t;
      tip.innerHTML = '<div class="tip-k">Notation</div><div class="tip-h">' + n.h + '</div><div class="tip-d">' + n.d +
        '</div><a class="ir tip-go" href="' + href + '">Defined in ' + esc(n.tl) + ' →</a>' +
        (canHover ? '<div class="tip-hint">Click the symbol to go to its definition.</div>' : '');
      return true;
    }
    var href = trg.getAttribute && trg.getAttribute('href');
    var parsed = parseHref(href);
    if (!parsed || !parsed.id) return false;
    if (MULTI && parsed.page && parsed.page !== PAGE){
      var kind = document.createElement('div');
      kind.className = 'tip-k';
      kind.textContent = 'On another page · loading…';
      tip.appendChild(kind);
      var h = document.createElement('div'); h.className = 'tip-h';
      h.textContent = trg.textContent.replace(/\s+/g, ' ').trim();
      tip.appendChild(h);
      loadPage(parsed.page).then(function(doc){
        if (cur !== trg) return;
        var ft = doc.getElementById(parsed.id);
        if (!ft) { kind.textContent = 'On another page'; return; }
        var c = document.importNode(ft, true);
        importGlyphs(c, doc);
        tip.innerHTML = '';
        if (!renderTarget(c, ft)) return;
        var a = document.createElement('a');
        a.className = 'ir tip-go';
        a.href = href;
        a.textContent = 'Open on its page →';
        tip.appendChild(a);
        place(trg);
      }, function(){ if (cur === trg) kind.textContent = 'On another page'; });
      var a = document.createElement('a');
      a.className = 'ir tip-go';
      a.href = href;
      a.textContent = 'Open →';
      tip.appendChild(a);
      return true;
    }
    var t = document.getElementById(parsed.id);
    if (!t) return false;
    return renderTarget(t.cloneNode(true), t);
  }
  // Fill the tip from a copy of an item; orig (in its own document) gives its section.
  function renderTarget(c, orig){
    var kind = document.createElement('div');
    kind.className = 'tip-k';
    if (orig.matches('.env')){
      var sec = orig.closest('section');
      kind.textContent = orig.getAttribute('data-label') + ' · ' + ((sec && sec.querySelector('.eyebrow')) || {textContent:''}).textContent;
      tip.appendChild(kind);
      tip.appendChild(stripIds(c));
    } else if (orig.matches('.apx')){
      kind.textContent = 'Appendix ' + orig.querySelector('.apx-n').textContent;
      tip.appendChild(kind);
      stripIds(c);
      var hd = c.querySelector('.apx-n'); if (hd) hd.remove();
      tip.appendChild(c);
    } else if (orig.matches('section')){
      kind.textContent = (orig.querySelector('.eyebrow') || {textContent:''}).textContent;
      tip.appendChild(kind);
      var h2 = document.createElement('div'); h2.className = 'tip-h';
      h2.textContent = orig.querySelector('h2').textContent;
      tip.appendChild(h2);
    } else return false;
    return true;
  }
  // Other pages: fetched once (the service worker usually serves them from cache).
  var pages = {};
  function loadPage(page){
    if (!pages[page]){
      pages[page] = fetch(page).then(function(r){
        if (!r.ok) throw new Error(r.status);
        return r.text();
      }).then(function(t){ return new DOMParser().parseFromString(t, 'text/html'); });
      pages[page].catch(function(){ delete pages[page]; });
    }
    return pages[page];
  }
  // Prerendered math draws glyphs from each page's own MathJax cache; copy the missing ones here.
  function importGlyphs(node, doc){
    var defs = document.querySelector('#MJX-SVG-global-cache defs');
    if (!defs){
      var svg = document.getElementById('MJX-SVG-global-cache');
      if (!svg){
        svg = document.createElementNS('http://www.w3.org/2000/svg', 'svg');
        svg.id = 'MJX-SVG-global-cache'; svg.style.display = 'none';
        document.body.appendChild(svg);
      }
      defs = document.createElementNS('http://www.w3.org/2000/svg', 'defs');
      svg.appendChild(defs);
    }
    var uses = node.querySelectorAll('use');
    for (var i = 0; i < uses.length; i++){
      var ref = uses[i].getAttribute('xlink:href') || uses[i].getAttribute('href') || '';
      if (ref.charAt(0) !== '#') continue;
      var id = ref.slice(1);
      if (document.getElementById(id)) continue;
      var g = doc.getElementById(id);
      if (g) defs.appendChild(document.importNode(g, true));
    }
  }
  function place(trg){
    var r = trg.getBoundingClientRect();
    tip.style.left = '0px'; tip.style.top = '0px';
    tip.hidden = false;
    var tw = tip.offsetWidth, th = tip.offsetHeight;
    var vw = document.documentElement.clientWidth, vh = window.innerHeight;
    var left = Math.max(12, Math.min(r.left + r.width/2 - tw/2, vw - tw - 12));
    var top = r.top - th - 10;
    if (top < 8) top = Math.min(r.bottom + 10, Math.max(8, vh - th - 8));
    tip.style.left = left + 'px'; tip.style.top = top + 'px';
  }
  function showTip(trg){
    clearTimeout(hideT); clearTimeout(showT);
    if (!fill(trg)){ hideTip(true); return; }
    cur = trg; tip._trigger = trg; tip.scrollTop = 0;
    place(trg);
  }
  function hideTip(now){
    clearTimeout(showT); clearTimeout(hideT);
    var f = function(){ tip.hidden = true; cur = null; };
    if (now) f(); else hideT = setTimeout(f, 220);
  }

  document.addEventListener('pointerover', function(e){
    if (e.pointerType !== 'mouse') return;
    if (tip.contains(e.target)){ clearTimeout(hideT); return; }
    var trg = trigger(e.target);
    if (!trg) return;
    if (trg === cur){ clearTimeout(hideT); return; }
    clearTimeout(showT);
    showT = setTimeout(function(){ showTip(trg); }, cur ? 60 : 160);
  });
  document.addEventListener('pointerout', function(e){
    if (e.pointerType !== 'mouse') return;
    var to = e.relatedTarget;
    if (to && (tip.contains(to) || (cur && cur.contains && cur.contains(to)))) return;
    if (tip.contains(e.target) || trigger(e.target)){ clearTimeout(showT); if (cur) hideTip(false); }
  });
  window.addEventListener('scroll', function(){ if (!tip.hidden) hideTip(true); }, {passive:true});
  document.addEventListener('keydown', function(e){ if (e.key === 'Escape') hideTip(true); });
  document.addEventListener('focusin', function(e){
    var a = e.target.closest && e.target.closest('a.ir, a.x');
    if (a && !tip.contains(a) && canHover && e.target.matches(':focus-visible')) showTip(a);
  });

  // ---------- clicks ----------
  document.addEventListener('click', function(e){
    var a = e.target.closest && e.target.closest('a.x, a.ir, a.bk');
    if (a){
      var parsed = parseHref(a.getAttribute('href'));
      if (!parsed || !parsed.id) return;
      var inTip = tip.contains(a);
      var from = inTip ? tip._trigger : a;
      var label = inTip ? whereOf(tip._trigger) : (a.getAttribute('data-from') || whereOf(a));
      if (MULTI && parsed.page && parsed.page !== PAGE){
        e.preventDefault();
        jumpRemote(parsed.page, parsed.id, from, label);
        return;
      }
      var t = document.getElementById(parsed.id);
      if (!t) return;
      e.preventDefault();
      jumpLocal(t, from, label);
      return;
    }
    var n = e.target.closest && !tip.contains(e.target) && e.target.closest('[class*="ntn-"]');
    if (n){
      var k = ntKey(n);
      if (canHover && NOTE[k]){
        var page = NOTE[k].tp || PAGE;
        var id = NOTE[k].t;
        if (MULTI && page && page !== PAGE) jumpRemote(page, id, n, whereOf(n));
        else {
          var d = document.getElementById(id);
          if (d) jumpLocal(d, n, whereOf(n));
        }
      } else {
        showTip(n);
      }
      return;
    }
    if (!tip.contains(e.target)) hideTip(true);
  });

  // ---------- contents drawer, "you are here", section steps ----------
  (function(){
    var drawer = document.getElementById('drawer');
    if (!drawer) return; // monolith has no drawer
    var menuBtn = document.querySelector('.tb-menu');
    var shade = document.querySelector('.dr-shade');
    var where = document.querySelector('.tb-where');
    var q = drawer.querySelector('.dr-q');
    var wide = window.matchMedia ? window.matchMedia('(min-width: 100rem)') : {matches: false};
    function isOpen(){ return wide.matches ? !document.body.classList.contains('dr-closed') : document.body.classList.contains('dr-open'); }
    function setOpen(open){
      if (wide.matches){
        document.body.classList.toggle('dr-closed', !open);
        try { localStorage.setItem('guide-drawer', open ? '' : 'closed'); } catch (_){}
      } else {
        document.body.classList.toggle('dr-open', open);
        shade.hidden = !open;
      }
      menuBtn.setAttribute('aria-expanded', String(open));
      if (open && !wide.matches){
        var c = drawer.querySelector('.dr-a.cur');
        if (c) c.scrollIntoView({block: 'center'});
        q.focus({preventScroll: true});
      }
    }
    try { if (localStorage.getItem('guide-drawer') === 'closed') document.body.classList.add('dr-closed'); } catch (_){}
    menuBtn.setAttribute('aria-expanded', String(isOpen()));
    menuBtn.addEventListener('click', function(){ setOpen(!isOpen()); });
    shade.addEventListener('click', function(){ setOpen(false); });
    drawer.querySelector('.dr-x').addEventListener('click', function(){ setOpen(false); });

    // Targets on this page, in document order (bare #hrefs are same-page links).
    var links = Array.prototype.slice.call(drawer.querySelectorAll('a.dr-a[href^="#"]'));
    var targets = [];
    links.forEach(function(a){
      var el = document.getElementById(a.getAttribute('href').slice(1));
      if (el) targets.push({el: el, a: a, box: el.parentElement && el.parentElement.closest('section')});
    });
    var curIdx = -1;
    // Children of an off-screen section are not laid out (content-visibility), so their own
    // rects are stale: decide from the section's rect unless the section is on screen.
    function topOf(t){
      if (t.box){
        var r = t.box.getBoundingClientRect();
        if (r.bottom < 0) return -Infinity;
        if (r.top > innerHeight) return Infinity;
      }
      return t.el.getBoundingClientRect().top;
    }
    function spy(){
      var line = innerHeight / 2, idx = -1; // go() centres its target, so the middle line agrees with jumps
      for (var i = 0; i < targets.length; i++){
        if (topOf(targets[i]) <= line) idx = i; else break;
      }
      if (idx === curIdx) return;
      if (curIdx >= 0) targets[curIdx].a.classList.remove('cur');
      curIdx = idx;
      if (idx < 0) return;
      var a = targets[idx].a;
      a.classList.add('cur');
      where.textContent = a.getAttribute('data-t');
      var d = a.closest('details');
      if (d && !d.open && !q.value) d.open = true;
      if (wide.matches && isOpen()){
        var b = drawer.querySelector('.dr-body'), r = a.getBoundingClientRect(), br = b.getBoundingClientRect();
        if (r.top < br.top || r.bottom > br.bottom) b.scrollTop += r.top - br.top - br.height / 3;
      }
    }
    var ticking = false;
    window.addEventListener('scroll', function(){
      if (ticking) return; ticking = true;
      requestAnimationFrame(function(){ ticking = false; spy(); });
    }, {passive: true});
    window.addEventListener('load', spy);
    spy();

    function jumpTo(el){
      if (!wide.matches) setOpen(false);
      go(el);
      if (history.replaceState) history.replaceState(null, '', '#' + el.id);
    }
    drawer.addEventListener('click', function(e){
      var a = e.target.closest && e.target.closest('a.dr-a');
      if (!a) return;
      var h = a.getAttribute('href');
      if (h.charAt(0) !== '#') return; // other page: ordinary navigation
      var el = document.getElementById(h.slice(1));
      if (!el) return;
      e.preventDefault();
      jumpTo(el);
    });
    function step(d){
      spy();
      var i = Math.max(0, Math.min(targets.length - 1, curIdx + d));
      if (curIdx < 0 && d < 0) return;
      if (targets[i]) jumpTo(targets[i].el);
    }
    var steps = document.querySelectorAll('.tb-steps [data-step]');
    for (var i = 0; i < steps.length; i++) steps[i].addEventListener('click', function(){ step(+this.getAttribute('data-step')); });

    // Filter: hide entries whose text does not match; open every group while filtering.
    q.addEventListener('input', function(){
      var v = q.value.trim().toLowerCase();
      var lis = drawer.querySelectorAll('.dr-body li');
      for (var i = 0; i < lis.length; i++){
        var a = lis[i].querySelector('a');
        lis[i].classList.toggle('hide', !!v && a.getAttribute('data-t').toLowerCase().indexOf(v) < 0);
      }
      var ds = drawer.querySelectorAll('details.dr-lec');
      for (var j = 0; j < ds.length; j++){
        var top = ds[j].querySelector('summary a').getAttribute('data-t').toLowerCase();
        var any = ds[j].querySelector('li:not(.hide)');
        if (v){ ds[j].dataset.was = ds[j].dataset.was || (ds[j].open ? '1' : '0'); ds[j].open = !!any; }
        else if (ds[j].dataset.was){ ds[j].open = ds[j].dataset.was === '1'; delete ds[j].dataset.was; }
        ds[j].classList.toggle('hide', !!v && !any && top.indexOf(v) < 0);
      }
    });
    q.addEventListener('keydown', function(e){
      if (e.key === 'Enter'){
        var a = drawer.querySelector('.dr-body li:not(.hide) a, details.dr-lec:not(.hide) summary a');
        if (a) a.click();
      }
    });

    document.addEventListener('keydown', function(e){
      if (e.key === 'Escape' && isOpen() && !wide.matches){ setOpen(false); menuBtn.focus(); return; }
      var t = e.target;
      if (e.ctrlKey || e.metaKey || e.altKey || (t && (t.isContentEditable || /^(INPUT|TEXTAREA|SELECT)$/.test(t.tagName)))) return;
      if (e.key === 'c'){ e.preventDefault(); setOpen(!isOpen()); }
      else if (e.key === '['){ step(-1); }
      else if (e.key === ']'){ step(1); }
    });
  })();

  // ---------- service worker + legacy single-page hash redirects ----------
  if ('serviceWorker' in navigator){
    window.addEventListener('load', function(){
      navigator.serviceWorker.register('sw.js').catch(function(){});
    });
  }
  if (PAGE === 'index.html' && location.hash.length > 1 && !document.getElementById(location.hash.slice(1))){
    fetch('site-manifest.json').then(function(r){ return r.json(); }).then(function(m){
      var id = location.hash.slice(1);
      var page = m.ids && m.ids[id];
      if (page && page !== 'index.html') location.replace(page + '#' + id);
    }).catch(function(){});
  }
})();
