// summitbrowser.works: small enhancements. Every page works without this.
(function () {
  'use strict';
  var root = document.documentElement;

  // Theme switch: follows the system until the visitor picks one.
  var toggle = document.querySelector('.theme-toggle');
  if (toggle) {
    toggle.hidden = false;
    toggle.addEventListener('click', function () {
      var current = root.dataset.theme ||
        (window.matchMedia('(prefers-color-scheme: light)').matches ? 'light' : 'dark');
      var next = current === 'light' ? 'dark' : 'light';
      root.dataset.theme = next;
      try { localStorage.setItem('summit-theme', next); } catch (_) {}
    });
  }

  // Close the mobile menu after following a link or pressing Escape.
  var mobile = document.querySelector('.mobile-nav');
  if (mobile) {
    mobile.addEventListener('click', function (event) {
      if (event.target.closest('a')) mobile.open = false;
    });
    document.addEventListener('keydown', function (event) {
      if (event.key === 'Escape') mobile.open = false;
    });
  }

  // Feature cards: the glow follows the pointer.
  document.querySelectorAll('.fcard').forEach(function (card) {
    card.addEventListener('pointermove', function (event) {
      var r = card.getBoundingClientRect();
      card.style.setProperty('--mx', (event.clientX - r.left) + 'px');
      card.style.setProperty('--my', (event.clientY - r.top) + 'px');
    });
  });

  // Copy buttons on commands.
  document.querySelectorAll('.copy[data-copy]').forEach(function (button) {
    if (!navigator.clipboard) return;
    button.hidden = false;
    button.addEventListener('click', function () {
      navigator.clipboard.writeText(button.dataset.copy).then(function () {
        button.classList.add('done');
        setTimeout(function () { button.classList.remove('done'); }, 1400);
      });
    });
  });

  // Compatibility: one Interop year at a time.
  var tablist = document.querySelector('.tabs[role="tablist"]');
  if (tablist) {
    var tabs = Array.prototype.slice.call(tablist.querySelectorAll('[role="tab"]'));
    var select = function (tab, focus) {
      tabs.forEach(function (t) {
        var on = t === tab;
        t.setAttribute('aria-selected', on ? 'true' : 'false');
        t.tabIndex = on ? 0 : -1;
        document.getElementById(t.getAttribute('aria-controls')).hidden = !on;
      });
      if (focus) tab.focus();
    };
    tablist.hidden = false;
    tabs.forEach(function (tab, i) {
      tab.addEventListener('click', function () { select(tab); });
      tab.addEventListener('keydown', function (event) {
        var d = event.key === 'ArrowRight' ? 1 : event.key === 'ArrowLeft' ? -1 : 0;
        if (d) select(tabs[(i + d + tabs.length) % tabs.length], true);
      });
    });
    select(tabs[0]);
  }

  // Features: mark the section being read in the side list.
  var toc = document.querySelectorAll('.toc a');
  if (toc.length && 'IntersectionObserver' in window) {
    var links = {};
    toc.forEach(function (a) { links[a.getAttribute('href').slice(1)] = a; });
    var observer = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (!entry.isIntersecting) return;
        toc.forEach(function (a) { a.classList.remove('on'); });
        var link = links[entry.target.id];
        if (link) link.classList.add('on');
      });
    }, { rootMargin: '-30% 0px -60% 0px' });
    document.querySelectorAll('.fsection[id]').forEach(function (s) { observer.observe(s); });
  }

  // Download: point at the visitor's system.
  var detected = document.querySelector('.detected');
  if (detected) {
    var ua = navigator.userAgent;
    var message = '', card = null;
    if (/Haiku/i.test(ua)) {
      // Static markup, so the two names link as they do in the rest of the site.
      message = 'You seem to be on <a class="airos-link" href="https://airos.works">air/OS</a> or ' +
        '<a class="airos-link" href="https://www.haiku-os.org">Haiku</a>: Summit is ready for you below.';
      card = document.getElementById('airos');
    } else if (/Android/i.test(ua)) {
      card = document.getElementById('android');
      // A download card once an Android build is published, a "coming soon" one before.
      message = card && card.classList.contains('dl-card')
        ? 'You seem to be on Android: Summit for Android is ready for you below.'
        : 'You seem to be on Android: Summit for Android is the next port. Watch GitHub for news.';
    } else if (/Windows/i.test(ua)) {
      card = document.getElementById('windows');
      message = card && card.classList.contains('dl-card')
        ? 'On a Windows PC? <a href="#windows">Get the 64-bit Windows installer</a>.'
        : 'Summit for Windows is coming soon.';
    } else if (/Linux|X11/i.test(ua)) {
      card = document.getElementById('linux');
      message = card && card.classList.contains('dl-card')
        ? (document.getElementById('appimage')
          ? 'On Linux? <a href="#linux">Get the packages for Ubuntu, Debian or Fedora</a>, or the <a href="#appimage">AppImage</a> for other distributions.'
          : 'On Linux? <a href="#linux">Get the packages for Ubuntu, Debian or Fedora</a>.')
        : 'Summit for Linux is coming soon.';
    }
    if (message) {
      detected.innerHTML = message;
      detected.hidden = false;
      if (card) card.classList.add('mine');
    }
  }
})();
