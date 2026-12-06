/* The Brew Moon Cafe — draft interactions */
(function () {
  'use strict';
  var U = 'https://images.unsplash.com/photo-';

  /* the moon tracks left to right along the bottom of the screen as the page scrolls */
  var still = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var dial = document.querySelector('.dial');
  function moon() {
    var h = document.documentElement;
    var p = h.scrollTop / Math.max(1, h.scrollHeight - h.clientHeight);
    p = Math.min(1, Math.max(0, p));
    var w = dial.offsetWidth, r = w / 2;
    var vw = window.innerWidth, vh = window.innerHeight;
    var x = vw * 0.06 + p * vw * 0.88 - r;   // straight run, left to right
    var y = vh - w - 18;                     // low, clear of the content
    dial.style.transform = 'translate3d(' + x.toFixed(1) + 'px,' + y.toFixed(1) + 'px,0)';
    /* phase: a thin crescent at either end, full halfway down the page */
    var lit = 0.22 + 0.78 * Math.sin(p * Math.PI);
    var cx = r + (p < 0.5 ? 1 : -1) * lit * w;
    var mask = 'radial-gradient(circle ' + r.toFixed(1) + 'px at ' + cx.toFixed(1) +
               'px 50%,transparent 98%,#000 99%)';
    dial.style.webkitMaskImage = mask;
    dial.style.maskImage = mask;
  }
  if (dial && !still) {
    var queued = false;
    var onMoon = function () {
      if (queued) { return; }
      queued = true;
      requestAnimationFrame(function () { queued = false; moon(); });
    };
    moon();
    window.addEventListener('scroll', onMoon, { passive: true });
    window.addEventListener('resize', onMoon);
  }

  /* live open / closed — Asia/Kolkata, real listed hours */
  // 0 Sun .. 6 Sat  → [openHour, closeHour] in 24h, null = closed
  var HOURS = { 0: [9, 22], 1: null, 2: [9, 22], 3: [9, 22], 4: [9, 22.5], 5: [9, 22.5], 6: [9, 22.5] };
  function ist() {
    var s = new Date().toLocaleString('en-US', { timeZone: 'Asia/Kolkata' });
    return new Date(s);
  }
  function statusText() {
    var d = ist(), day = d.getDay(), t = d.getHours() + d.getMinutes() / 60, h = HOURS[day];
    if (!h) { return { open: false, text: 'Closed Mondays · Back Tuesday 9 AM' }; }
    if (t < h[0]) { return { open: false, text: 'Opens at 9 AM' }; }
    if (t >= h[1]) { return { open: false, text: 'Closed for tonight' }; }
    var m = h[1] === 22.5 ? '10:30 PM' : '10 PM';
    return { open: true, text: 'Open now · until ' + m };
  }
  var pill = document.getElementById('status');
  if (pill) {
    var s = statusText();
    pill.querySelector('.txt').textContent = s.text;
    if (!s.open) { pill.classList.add('shut'); }
  }
  /* reveal on scroll */
  var io = new IntersectionObserver(function (es) {
    es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } });
  }, { threshold: 0.08, rootMargin: '0px 0px -60px 0px' });
  document.querySelectorAll('.r').forEach(function (el) { io.observe(el); });

  /* hero parallax */
  var heroImg = document.querySelector('.hero__img img');
  if (heroImg) {
    window.addEventListener('scroll', function () {
      var y = window.scrollY;
      if (y < window.innerHeight * 1.2) { heroImg.style.transform = 'translateY(' + y * 0.22 + 'px)'; }
    }, { passive: true });
  }

  /* drag-to-scroll reel */
  var reel = document.querySelector('.reel');
  if (reel) {
    var down = false, startX = 0, startL = 0;
    reel.addEventListener('pointerdown', function (e) {
      down = true; startX = e.clientX; startL = reel.scrollLeft; reel.classList.add('drag');
    });
    window.addEventListener('pointerup', function () { down = false; reel.classList.remove('drag'); });
    reel.addEventListener('pointermove', function (e) {
      if (!down) { return; }
      e.preventDefault();
      reel.scrollLeft = startL - (e.clientX - startX) * 1.4;
    });
  }

  /* nav stays put; it picks up a scrim once it leaves the hero */
  var nav = document.querySelector('.nav');
  if (nav) {
    var scrim = function () { nav.classList.toggle('stuck', window.scrollY > 80); };
    window.addEventListener('scroll', scrim, { passive: true });
    scrim();
  }

  /* menu page: the section filters stay on screen and track where you are */
  var jump = document.querySelector('.mjump');
  if (jump) {
    var links = [].slice.call(jump.querySelectorAll('a'));
    var secs = links.map(function (a) { return document.querySelector(a.getAttribute('href')); });
    var here = -1;
    var spy = function () {
      var y = window.scrollY + 170, cur = 0;
      secs.forEach(function (sec, i) { if (sec && sec.offsetTop <= y) { cur = i; } });
      if (cur === here) { return; }
      here = cur;
      links.forEach(function (a, i) { a.classList.toggle('is-here', i === cur); });
      var a = links[cur];
      jump.scrollTo({ left: Math.max(0, a.offsetLeft - jump.clientWidth / 2 + a.offsetWidth / 2),
                      behavior: still ? 'auto' : 'smooth' });
    };
    window.addEventListener('scroll', spy, { passive: true });
    spy();
  }

  /* year */
  var y = document.getElementById('yr');
  if (y) { y.textContent = new Date().getFullYear(); }
})();
