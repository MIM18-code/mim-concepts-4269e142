/* MindInMotion, refined current site. Plain JavaScript, no framework. */
(function () {
  'use strict';
  var d = document;
  var reduce = window.matchMedia ? window.matchMedia('(prefers-reduced-motion: reduce)') : { matches: false };
  d.documentElement.classList.add('js');

  /* Pictures that move with the scroll are done in site.css; a browser that can't do that gets the plain fade below. */
  var linked = !reduce.matches && !!(window.CSS && CSS.supports && CSS.supports('(animation-timeline: view()) and (animation-range: entry)'));

  /* ----- header -----
     On the homepage it is clear over the opening video and solid after it. On every page it slips away going down, so the
     work has the whole screen, and comes back as soon as the visitor scrolls up, reaches the top or tabs into it. ----- */
  var hdr = d.querySelector('.hdr');
  if (hdr) {
    var over = hdr.classList.contains('over') && d.querySelector('.hero');
    var lastY = window.scrollY, turn = lastY, down = false;
    var onScroll = function () {
      var y = Math.max(0, window.scrollY);   /* Safari's bounce at the top reports less than zero */
      if (over) hdr.classList.toggle('scrolled', y > (linked ? over.offsetHeight - 2 * hdr.offsetHeight : 24));
      if (y !== lastY && (y > lastY) !== down) { down = y > lastY; turn = lastY; }
      lastY = y;
      if (reduce.matches || y < 160 || hdr.querySelector('[aria-expanded="true"]')) hdr.classList.remove('away');
      else if (down && y - turn > 24) hdr.classList.add('away');
      else if (!down && turn - y > 24) hdr.classList.remove('away');
    };
    window.addEventListener('scroll', onScroll, { passive: true });
    hdr.addEventListener('focusin', function () { hdr.classList.remove('away'); });
    onScroll();
  }

  /* ----- services dropdown ----- */
  d.querySelectorAll('.dd-btn').forEach(function (btn) {
    var menu = d.getElementById(btn.getAttribute('aria-controls'));
    function set(open) { btn.setAttribute('aria-expanded', open ? 'true' : 'false'); menu.classList.toggle('open', open); }
    /* A mouse opens it by pointing, as well as by clicking. The short wait before it shuts forgives a slip off the edge,
       and a click just after pointing keeps it open rather than closing what the visitor was reaching for. */
    var li = btn.parentNode, shut = null, pointed = 0;
    li.addEventListener('pointerenter', function (e) {
      if (e.pointerType !== 'mouse') return;
      clearTimeout(shut);
      if (btn.getAttribute('aria-expanded') !== 'true') { set(true); pointed = Date.now(); }
    });
    li.addEventListener('pointerleave', function (e) {
      if (e.pointerType !== 'mouse') return;
      clearTimeout(shut);
      shut = setTimeout(function () { if (!menu.contains(d.activeElement)) set(false); }, 180);
    });
    btn.addEventListener('click', function (e) {
      e.stopPropagation();
      if (e.detail && Date.now() - pointed < 600) return;
      set(btn.getAttribute('aria-expanded') !== 'true');
    });
    d.addEventListener('click', function (e) { if (!menu.contains(e.target)) set(false); });
    d.addEventListener('keydown', function (e) { if (e.key === 'Escape' && btn.getAttribute('aria-expanded') === 'true') { set(false); btn.focus(); } });
    menu.addEventListener('focusout', function (e) { if (!menu.contains(e.relatedTarget) && e.relatedTarget !== btn) set(false); });
  });

  /* ----- mobile menu ----- */
  var mnav = d.getElementById('mnav');
  var mbtn = d.querySelector('.menu-btn');
  if (mnav && mbtn) {
    var mclose = mnav.querySelector('.mnav-close');
    var openMenu = function () { mnav.classList.add('open'); mbtn.setAttribute('aria-expanded', 'true'); d.body.style.overflow = 'hidden'; mclose.focus(); };
    var closeMenu = function () { mnav.classList.remove('open'); mbtn.setAttribute('aria-expanded', 'false'); d.body.style.overflow = ''; mbtn.focus(); };
    mbtn.addEventListener('click', openMenu);
    mclose.addEventListener('click', closeMenu);
    // Unlock the page before the browser follows a same-page link to the quote form.
    mnav.addEventListener('click', function (e) {
      if (!e.target.closest('a[href^="#"]') || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return;
      closeMenu();
    });
    d.addEventListener('keydown', function (e) { if (e.key === 'Escape' && mnav.classList.contains('open')) closeMenu(); });
    mnav.addEventListener('keydown', function (e) {
      if (e.key !== 'Tab') return;
      var f = mnav.querySelectorAll('a, button');
      var first = f[0], last = f[f.length - 1];
      if (e.shiftKey && d.activeElement === first) { e.preventDefault(); last.focus(); }
      else if (!e.shiftKey && d.activeElement === last) { e.preventDefault(); first.focus(); }
    });
    /* a phone turned sideways or a window dragged wider can cross into the desktop layout with the menu open:
       shut it without moving focus, or the page stays locked under a black sheet */
    var wide = window.matchMedia ? window.matchMedia('(min-width: 1081px)') : null;
    var onWide = function () {
      if (!wide.matches || !mnav.classList.contains('open')) return;
      mnav.classList.remove('open'); mbtn.setAttribute('aria-expanded', 'false'); d.body.style.overflow = '';
    };
    if (wide && wide.addEventListener) wide.addEventListener('change', onWide);
  }

  /* ----- banner reels (home hero and the service banners): muted, looped, behind the heading.
     They start only when motion is fine and the visitor hasn't asked to save data. The reel is shown only while the
     player says it is really playing; at every other moment (loading, buffering, paused, an error page, a blocked
     player) the still stays on top, so no player interface or error screen can show. Off screen or in a hidden tab
     the reel is paused, so it stops streaming video nobody is watching. ----- */
  d.querySelectorAll('.hero-media[data-bg]').forEach(function (heroMedia) {
    if (reduce.matches || (navigator.connection && navigator.connection.saveData)) return;
    var startBg = function () {
      var f = d.createElement('iframe');
      var bg = heroMedia.getAttribute('data-bg');
      var yt = bg.indexOf('youtube:') === 0;
      var origin = yt ? 'https://www.youtube-nocookie.com' : 'https://player.vimeo.com';
      var showing = null, inView = true, wantPlay = true, heard = false, asking = null;
      function send(msg) { if (f.contentWindow) f.contentWindow.postMessage(JSON.stringify(msg), origin); }
      function show(delay) {
        if (showing || f.classList.contains('ready')) return;
        showing = setTimeout(function () { showing = null; f.classList.add('ready'); }, delay);
      }
      function hide() { clearTimeout(showing); showing = null; f.classList.remove('ready'); }
      if (yt) {
        /* YouTube has no background mode: no controls, muted, looped through a one-video playlist, and the player
           oversized so its title bar and logo sit outside the banner (site.css). When playback starts or resumes,
           YouTube keeps a previous / pause / next cluster in the middle of the picture for about three and a half
           seconds, so the reel is uncovered only once it has been playing for longer than that. */
        var id = bg.slice(8);
        f.src = origin + '/embed/' + id + '?autoplay=1&mute=1&loop=1&playlist=' + id +
          '&controls=0&disablekb=1&fs=0&iv_load_policy=3&modestbranding=1&playsinline=1&rel=0&enablejsapi=1' +
          '&origin=' + encodeURIComponent(location.origin);
        f.className = 'yt';
      } else {
        f.src = origin + '/video/' + bg + '?background=1&autoplay=1&loop=1&muted=1&dnt=1';
      }
      window.addEventListener('message', function (e) {
        if (e.source !== f.contentWindow || e.origin !== origin) return;
        var m; try { m = typeof e.data === 'string' ? JSON.parse(e.data) : e.data; } catch (err) { return; }
        if (!m) return;
        if (yt) {
          var state = m.event === 'onStateChange' ? m.info : m.info && m.info.playerState;
          if (typeof state !== 'number') return;
          if (state === 1 && !wantPlay) send({ event: 'command', func: 'pauseVideo', args: [] });   /* started while off screen */
          else if (state === 1) show(4500);
          else hide();
        } else if (m.event === 'ready' || m.method === 'ping') {
          /* Vimeo's player is up: ask it to report playback. The clock ticking ("timeupdate", which this player
             sends under its older name "playProgress") is the proof that the picture is really moving. */
          if (heard) return;
          heard = true; clearInterval(asking);
          ['playing', 'timeupdate', 'bufferstart', 'bufferend', 'pause', 'ended', 'error'].forEach(function (ev) {
            send({ method: 'addEventListener', value: ev });
          });
          if (!wantPlay) send({ method: 'pause' });
        } else if (m.event === 'playing' || ((m.event === 'timeupdate' || m.event === 'playProgress') && m.data && m.data.seconds > 0)) {
          if (wantPlay) show(500);
        } else if (m.event === 'bufferstart' || m.event === 'pause' || m.event === 'ended' || m.event === 'finish' || m.event === 'error') {
          hide();
        }
      });
      f.title = 'Background reel (muted)';
      f.setAttribute('aria-hidden', 'true');
      f.setAttribute('tabindex', '-1');
      f.allow = 'autoplay; fullscreen';
      f.addEventListener('load', function () {
        if (yt) send({ event: 'listening', id: 1, channel: 'widget' });
        else {
          /* Vimeo answers a "ping" only once its player has started, which is some time after the frame loads,
             so keep asking for a while. If it never answers (blocked, offline, an error page) the still stays. */
          var tries = 0;
          clearInterval(asking);
          asking = setInterval(function () { if (heard || ++tries > 75) clearInterval(asking); else send({ method: 'ping' }); }, 400);
          send({ method: 'ping' });
        }
        sync();
      });
      function sync() {
        var play = inView && !d.hidden;
        if (play === wantPlay) return;
        wantPlay = play;
        if (!play) hide();
        if (yt) send({ event: 'command', func: play ? 'playVideo' : 'pauseVideo', args: [] });
        else send({ method: play ? 'play' : 'pause' });
      }
      if ('IntersectionObserver' in window) {
        new IntersectionObserver(function (en) { inView = en[en.length - 1].isIntersecting; sync(); }).observe(heroMedia);
      }
      d.addEventListener('visibilitychange', sync);
      heroMedia.appendChild(f);
    };
    if (d.readyState === 'complete') setTimeout(startBg, 600); else window.addEventListener('load', function () { setTimeout(startBg, 600); });
  });

  /* ----- thumbnails fade in as they scroll into view, as on the Squarespace site (Joshua, 2026-10-20).
     Ones already on screen when the page loads show straight away, and reduced motion skips it. Nothing is
     hidden from search: the tiles are in the page either way, only their opacity changes.
     Only for browsers that can't tie the pictures to the scroll itself (see "moving down the page" in site.css). ----- */
  if (!linked && !reduce.matches && 'IntersectionObserver' in window) {
    var fadeIo = new IntersectionObserver(function (en) {
      en.forEach(function (e) {
        if (!e.isIntersecting) return;
        var t = e.target, grid = t.parentNode;
        var cols = getComputedStyle(grid).gridTemplateColumns.split(' ').length || 1;
        var i = [].filter.call(grid.children, function (c) { return !c.hidden; }).indexOf(t);
        t.style.transitionDelay = (i < 0 ? 0 : i % cols) * 90 + 'ms';
        t.classList.add('in');
        fadeIo.unobserve(t);
      });
    }, { rootMargin: '0px 0px -8% 0px' });
    d.querySelectorAll('.grid > .tile, .svcs > .svc').forEach(function (t) {
      if (t.getBoundingClientRect().top < window.innerHeight) return;
      t.classList.add('fade');
      fadeIo.observe(t);
    });
  }

  /* ----- once the page is up, fetch the pictures further down it, so none of them pops in late while scrolling.
     Computers only, and not for visitors saving data. ----- */
  if (window.matchMedia && window.matchMedia('(hover: hover)').matches && !(navigator.connection && navigator.connection.saveData)) {
    window.addEventListener('load', function () {
      setTimeout(function () { d.querySelectorAll('main img[loading="lazy"]').forEach(function (img) { img.loading = 'eager'; }); }, 1500);
    });
  }

  /* ----- video player ----- */
  var player = d.getElementById('player');
  var frame = player && player.querySelector('.player-frame');
  var ptitle = player && player.querySelector('.player-title');
  var lastOpener = null;
  function embedUrl(btn) {
    var v = btn.getAttribute('data-vimeo');
    var y = btn.getAttribute('data-youtube');
    if (v) {
      var parts = v.split('?h=');
      return 'https://player.vimeo.com/video/' + parts[0] + '?autoplay=1&title=0&byline=0&portrait=0&dnt=1' + (parts[1] ? '&h=' + parts[1] : '');
    }
    if (y) return 'https://www.youtube-nocookie.com/embed/' + y + '?autoplay=1&rel=0&modestbranding=1';
    return null;
  }
  /* fade out, then close; with reduced motion it closes at once */
  function closePlayer() {
    if (!player || !player.open || player.classList.contains('closing')) return;
    if (reduce.matches) { player.close(); return; }
    player.classList.add('closing');
    setTimeout(function () { if (player.open) player.close(); }, 180);
  }
  if (player) {
    player.addEventListener('close', function () { player.classList.remove('closing'); frame.innerHTML = ''; frame.style.backgroundImage = ''; if (lastOpener) lastOpener.focus(); });
    player.addEventListener('cancel', function (e) { if (!reduce.matches && e.cancelable) { e.preventDefault(); closePlayer(); } });   /* Escape */
    player.querySelector('.player-close').addEventListener('click', closePlayer);
    player.addEventListener('click', function (e) { if (e.target === player) closePlayer(); });
  }
  /* the stills were buttons before they were links, and a button answers to the space bar: keep that */
  d.addEventListener('keydown', function (e) {
    if (e.key !== ' ' && e.key !== 'Spacebar') return;
    var a = e.target.closest && e.target.closest('a[data-vimeo], a[data-youtube]');
    if (a) { e.preventDefault(); a.click(); }
  });
  d.addEventListener('click', function (e) {
    var btn = e.target.closest('[data-vimeo], [data-youtube]');
    if (!btn || !player || typeof player.showModal !== 'function') return;
    if (e.button || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return;   /* new tab, new window: let the link work */
    var url = embedUrl(btn);
    if (!url) return;
    e.preventDefault();
    lastOpener = btn;
    ptitle.textContent = btn.getAttribute('data-title') || 'Video';
    frame.innerHTML = '';
    var f = d.createElement('iframe');
    f.src = url;
    f.title = btn.getAttribute('data-title') || 'Video';
    f.allow = 'autoplay; fullscreen; picture-in-picture';
    f.setAttribute('allowfullscreen', '');
    /* the project's still holds the frame until the video's own player is up */
    var pic = btn.querySelector('img');
    frame.style.backgroundImage = pic && pic.currentSrc ? 'url("' + pic.currentSrc + '")' : '';
    var up = function () { f.classList.add('ready'); };
    f.addEventListener('load', up);
    setTimeout(up, 2500);
    frame.appendChild(f);
    player.showModal();
  });

  /* ----- work filters ----- */
  d.querySelectorAll('[data-filters]').forEach(function (bar) {
    var grid = d.getElementById(bar.getAttribute('data-filters'));
    var tiles = [].slice.call(grid.querySelectorAll('.tile'));
    var status = bar.parentNode.querySelector('.filter-status');
    var swap = null;
    bar.querySelectorAll('button').forEach(function (b) {
      b.addEventListener('click', function () {
        var cat = b.getAttribute('data-cat');
        if (b.getAttribute('aria-pressed') === 'true') return;
        bar.querySelectorAll('button').forEach(function (o) { o.setAttribute('aria-pressed', o === b ? 'true' : 'false'); });
        clearTimeout(swap);
        if (reduce.matches) { apply(cat); return; }
        grid.classList.add('swap');
        swap = setTimeout(function () { apply(cat); grid.classList.remove('swap'); }, 140);
      });
    });
    function apply(cat) {
      var shown = 0;
      tiles.forEach(function (t) {
        var cats = (t.getAttribute('data-cats') || '').split(' ');
        var show = cat === 'all' ? t.hasAttribute('data-all') : cats.indexOf(cat) > -1;
        t.hidden = !show;
        if (show) shown++;
      });
      if (status) status.textContent = shown + ' ' + (shown === 1 ? 'project' : 'projects') + ' shown';
    }
  });

  /* ----- slideshows: advance on their own every few seconds.
     Pause on hover or keyboard focus, when off screen or the tab is hidden, and when the visitor
     asks for reduced motion. No pause button (Joshua, 2026-10-15). ----- */
  d.querySelectorAll('.show').forEach(function (show) {
    var slides = [].slice.call(show.querySelectorAll('.show-stage figure'));
    if (slides.length < 2) return;
    var n = show.querySelector('.show-n');
    var cap = show.querySelector('.show-cap');
    var bar = show.querySelector('.show-progress');
    var dur = parseInt(show.getAttribute('data-interval') || '5000', 10);
    show.style.setProperty('--dur', dur + 'ms');
    var i = 0, timer = null, hovering = false, focused = false, visible = true, stopped = reduce.matches;

    function load(k) {
      var img = slides[k].querySelector('img[data-src]');
      if (!img) return;
      var set = img.getAttribute('data-srcset');
      if (set) { img.srcset = set; img.removeAttribute('data-srcset'); }
      img.src = img.getAttribute('data-src'); img.removeAttribute('data-src');
    }
    function paint() {
      slides.forEach(function (s, k) { s.classList.toggle('on', k === i); s.setAttribute('aria-hidden', k === i ? 'false' : 'true'); });
      if (n) n.textContent = (i + 1) + ' / ' + slides.length;
      if (cap) cap.textContent = slides[i].querySelector('img').getAttribute('alt') || '';
      load((i + 1) % slides.length);                   /* fetch both neighbours, so Next and Previous never show an empty frame */
      load((i - 1 + slides.length) % slides.length);
    }
    function restartBar() {
      if (!bar) return;
      show.classList.remove('playing');
      void bar.offsetWidth;
      if (running()) show.classList.add('playing');
    }
    function go(step) { i = (i + step + slides.length) % slides.length; load(i); paint(); schedule(); }
    function running() { return !stopped && !hovering && !focused && visible && !d.hidden; }
    function schedule() {
      clearTimeout(timer);
      restartBar();
      if (running()) timer = setTimeout(function () { go(1); }, dur);
    }
    show.querySelector('.prev').addEventListener('click', function () { go(-1); });
    show.querySelector('.next').addEventListener('click', function () { go(1); });
    /* only a real mouse pauses it: a tap also sends "mouse enter" but never "mouse leave", which used to stop the
       slideshow for good on phones */
    show.addEventListener('pointerenter', function (e) { if (e.pointerType === 'mouse') { hovering = true; schedule(); } });
    show.addEventListener('pointerleave', function (e) { if (e.pointerType === 'mouse') { hovering = false; schedule(); } });
    show.addEventListener('focusin', function (e) {
      var kb = true;
      try { kb = e.target.matches(':focus-visible'); } catch (err) { /* older browsers */ }
      if (kb) { focused = true; schedule(); }
    });
    show.addEventListener('focusout', function (e) { if (!show.contains(e.relatedTarget)) { focused = false; schedule(); } });
    var x0 = null, y0 = 0;
    show.addEventListener('touchstart', function (e) {
      if (e.touches.length > 1) { x0 = null; return; }   /* two fingers is a pinch, not a swipe */
      x0 = e.touches[0].clientX; y0 = e.touches[0].clientY;
    }, { passive: true });
    show.addEventListener('touchcancel', function () { x0 = null; });
    show.addEventListener('touchend', function (e) {
      if (x0 === null) return;
      var dx = e.changedTouches[0].clientX - x0, dy = e.changedTouches[0].clientY - y0;
      if (Math.abs(dx) > 40 && Math.abs(dx) > 2 * Math.abs(dy)) go(dx < 0 ? 1 : -1);   /* a sideways swipe, not a scroll */
      x0 = null;
    });
    if ('IntersectionObserver' in window) {
      new IntersectionObserver(function (en) { visible = en[0].isIntersecting; schedule(); }, { threshold: .25 }).observe(show);
    }
    d.addEventListener('visibilitychange', schedule);
    if (reduce.addEventListener) reduce.addEventListener('change', function () { stopped = reduce.matches; schedule(); });
    paint();
    schedule();
  });

  /* review-only:start */
  /* ----- quote forms on the review copy (<html data-review>): check the fields and say they didn't send.
     The launch build leaves this block out, and the forms there are plain Netlify forms. ----- */
  if (d.documentElement.hasAttribute('data-review')) {
    d.querySelectorAll('form.form').forEach(function (form) {
      form.addEventListener('submit', function (e) {
        e.preventDefault();
        if (!form.reportValidity()) return;
        var st = form.querySelector('.form-status');
        st.hidden = false;
        st.textContent = 'This is the review copy of the site, so the form doesn’t send. On mindinmotion.tv it goes to Josh and Victor.';
        st.focus();
      });
    });
  }
  /* review-only:end */
})();
