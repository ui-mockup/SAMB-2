/* SAMB Portal v1-1 — menu, hero slider, news filter, service tabs, search, language (shared by all pages) */
(function () {
  'use strict';
  var $ = function (s, c) { return (c || document).querySelector(s); };
  var $$ = function (s, c) { return [].slice.call((c || document).querySelectorAll(s)); };
  var html = document.documentElement;
  var reduced = window.matchMedia('(prefers-reduced-motion:reduce)').matches;

  /* ================= Language (BM / EN) ================= */
  var EN = {
    skip: 'Skip to main content', search: 'Search', a11y: 'Accessibility tools', menu: 'Open menu', close: 'Close', toTop: 'Back to top',
    payBill: 'Pay Bill', prev: 'Previous slide', next: 'Next slide', heroAria: 'Highlights', notice: 'Announcements', filter: 'Filter by category',
    mHome: 'Home', mCorporate: 'Corporate', mServices: 'Services', mGov: 'Governance', mMedia: 'Media', mComplaint: 'Complaints', mContact: 'Contact', mStaff: 'SAMB Staff',
    sBackground: 'About SAMB', sBackgroundD: 'History & establishment', sVision: 'Vision & Mission', sVisionD: 'Direction and core values',
    sOrg: 'Organisation Chart', sOrgD: 'Organisational structure', sMgmt: 'SAMB Management', sMgmtD: 'Board & top management', sPolicy: 'SAMB Policies', sPolicyD: 'Company policies',
    sCareer: 'Careers', sCareerD: 'Career opportunities at SAMB',
    gBill: 'Account & Billing', gSupply: 'Water Supply', gRef: 'Customer Reference', gIntegrity: 'Integrity & Anti-Corruption', gProcure: 'Procurement',
    sNewSupply: 'New Water Supply Application', sPayBill: 'Bill Payment', sCheckBill: 'Bill Enquiry', sMeter: 'Meter Testing', sReconnect: 'Reconnection',
    sCut: 'Water Supply Disconnection', sTariff: 'Melaka Water Tariff Rates', sPlumber: 'Licensed Plumbers', sCharter: 'Client Charter', sTender: 'Tenders / Quotations',
    sCulture: 'Integrity Culture', sForms: 'Download Forms', sEthics: 'Business Partner Code of Ethics', sCircular: 'Integrity Circulars', sAntiGraft: 'Integrity & Anti-Corruption Policy', sIntInfo: 'Integrity Info',
    promoTag: 'Online service', promoTitle: 'Check & pay your water bill online', promoCta: 'Check bill',
    promoTag2: 'Confidential & protected', promoTitle2: 'Report misconduct through the Whistleblowing channel', promoCta2: 'Make a report',
    sNews: 'News & Announcements', sNewsD: 'Latest updates from SAMB', sGallery: 'Gallery', sGalleryD: 'Photos of activities & programmes', sIntGallery: 'Integrity Gallery', sIntGalleryD: 'Integrity activities & programmes',
    sVideo: 'Video', sVideoD: 'Corporate & awareness videos', sBulletin: 'Bulletin', sBulletinD: 'SAMB periodic publication',
    sPublic: 'Public Complaints', sPublicD: 'Supply disruption, leaks & bills', sHotline: '15800 Hotline', sHotlineD: '24-hour complaint line', sWa: 'WhatsApp 013-751 5800', sWaD: 'Messages only',
    sWhistle: 'Integrity Complaints & Whistleblowing', sWhistleD: 'Confidential reporting channel', sStaffPortal: 'SAMB Staff Portal', sStaffPortalD: 'Internal staff information', sHr: 'MyWinHR', sHrD: 'Human resource system',
    h1t: 'Clean water for every home in Melaka.', h1d: 'Syarikat Air Melaka Berhad delivers safe, quality and continuous water supply to people across Melaka.',
    h2t: 'Manage your water account & bills, anytime.', h2d: 'Check, pay and download bills through e-Billing, JomPAY or appointed payment agents.',
    h3t: 'Value water. Every drop counts.', h3d: 'Join the Value Water campaign with SAMB — small steps at home make a big difference to Melaka’s water supply.',
    heroCta1: 'Our Services', heroCta2: 'Make a Complaint', hotline: '24-Hour Complaint Line',
    t1: 'Water tariff adjustment under the Tariff Setting Mechanism (TSM) effective 1 August 2025', t2: 'SAMB payment counter operating hours have been updated', t3: 'Report any misconduct through the Integrity Complaints & Whistleblowing channel',
    svcTitle: 'Our Services', svcLead: 'Choose a category to find the service you need.', hubTabs: 'Service categories', hubHelp: 'Need urgent help?', b2t: 'Payment Agents',
    hcat1: 'Account & Billing', hcat1d: 'Check, pay & manage your account', hcat2: 'Water Supply', hcat2d: 'Applications & connections',
    hcat3: 'Complaints & Help', hcat3d: 'Disruptions, leaks & assistance', hcat4: 'Business & Procurement', hcat4d: 'Tenders, forms & partners',
    hp1t: 'Manage your water account with ease', hp1d: 'Check your latest bill, pay online and find out the tariff rates that apply.', hp1c: 'Check Bill Now',
    hp2t: 'Water supply for your home & premises', hp2d: 'Apply for a new water supply, reconnect your supply or request a meter accuracy test.', hp2c: 'Apply for New Supply',
    hp3t: 'We are here to help, 24 hours a day', hp3d: 'Report supply disruptions or pipe leaks, and find a registered plumber.', hp3c: 'Make a Complaint',
    hp4t: 'Business opportunities with SAMB', hp4d: 'Follow the latest tenders and quotations, download forms and refer to the business partner code of ethics.', hp4c: 'View Latest Tenders',
    hl1: 'e-Billing 24/7', hl2: 'JomPAY & online banking', hl3: 'Appointed counters & agents', hl4: 'Domestic & non-domestic',
    hl5: 'Housing & individual', hl6: 'After supply disconnection', hl7: 'Procedures & notices', hl8: 'Check meter accuracy',
    hl9: 'Online complaint form', hl10: 'Registered plumbers', hl11: 'Latest procurement notices', hl12: 'Official SAMB forms', hl13: 'Integrity guide for partners', hl14: 'Our service commitment',
    newsTitle: 'News & Announcements', fAll: 'All', catTariff: 'Tariff', catNotice: 'Notice', catIntegrity: 'Integrity', catSupply: 'Supply',
    mAug: 'Aug', mJun: 'Jun', mMay: 'May', readMore: 'Read more', allNews: 'View All News', newsEmpty: 'No news in this category.',
    n1: 'Water Tariff Adjustment under the Tariff Setting Mechanism (TSM)', n1d: 'General FAQ and SAMB 2025 media statement on the water tariff adjustment in Melaka.',
    n2: 'Counter Operating Hours', n3: 'Anti-Corruption Documentation — Organisational Anti-Corruption Plan 2022–2026', n4: 'Ruling on Certifying New Water Supply in Melaka', n5: 'Implementation of Non-Domestic Water Tariff Adjustment',
    campBadge: 'Value Water Campaign with SAMB', campT1: 'Every drop', campT2: 'counts.',
    campLead: 'The water that reaches your tap goes through a long treatment and distribution process. Let’s save water together for Melaka and the generations to come.',
    tip1: 'Shorter showers', tip1d: 'Cut 2 minutes and save dozens of litres a day.', tip2: 'Turn off the tap', tip2d: 'While brushing teeth and soaping dishes.',
    tip3: 'Fix leaks', tip3d: 'A dripping tap can waste thousands of litres a month.', tip4: 'Reuse water', tip4d: 'Use vegetable rinse water for your plants.',
    campImg: 'SAMB Save Water Save Nature campaign', campChip: 'Saving water starts at home',
    since: 'Corporatised', aboutTitle: 'Protecting every drop for generations to come.',
    aboutText: 'SAMB is responsible for planning, treating and distributing clean water throughout Melaka — from dams and treatment plants to the tap in your home.',
    st1: 'Water treatment plants', st2: 'Kilometres of pipe', st3: 'Customer accounts', st4: 'Supply coverage', aboutCta: 'Get to know SAMB',
    payTitle: 'Payment Channels & Strategic Partners',
    footAbout: 'Delivering clean, safe and continuous water to the people of Melaka.', contactTitle: 'Contact Us', waOnly: 'WhatsApp only', map: 'View Location',
    fLinks: 'Quick Links', visitTitle: 'Visitor Statistics', v1: 'Today', v2: 'This month', v3: 'Total visitors',
    rights: 'All rights reserved.', fPrivacy: 'Privacy Policy', fSecurity: 'Security Policy', fDisclaimer: 'Disclaimer', fSitemap: 'Sitemap',
    searchTitle: 'Search', searchLabel: 'Search keyword', searchPh: 'Search information, services or forms…', searchBtn: 'Search', popular: 'Popular searches',
    noResult: 'No matching pages. Press Search to search the whole site.'
  };
  if (window.PAGE_EN) Object.keys(window.PAGE_EN).forEach(function (k) { EN[k] = window.PAGE_EN[k]; });
  var BM = { noResult: 'Tiada halaman sepadan. Tekan Cari untuk carian penuh laman.' };
  var lang = 'ms';
  try { lang = localStorage.getItem('samb-lang') === 'en' ? 'en' : 'ms'; } catch (e) { }
  function t(k) { return (lang === 'en' ? EN[k] : BM[k]) || BM[k] || k; }

  function setLang(l) {
    lang = l === 'en' ? 'en' : 'ms';
    $$('[data-i18n]').forEach(function (el) {
      var k = el.dataset.i18n; if (!(k in BM)) BM[k] = el.textContent;
      el.textContent = lang === 'en' && EN[k] ? EN[k] : BM[k];
    });
    $$('[data-i18n-aria]').forEach(function (el) {
      var k = el.dataset.i18nAria, key = 'aria:' + k; if (!(key in BM)) BM[key] = el.getAttribute('aria-label');
      el.setAttribute('aria-label', lang === 'en' && EN[k] ? EN[k] : BM[key]);
    });
    $$('[data-i18n-ph]').forEach(function (el) {
      var k = el.dataset.i18nPh, key = 'ph:' + k; if (!(key in BM)) BM[key] = el.placeholder;
      el.placeholder = lang === 'en' && EN[k] ? EN[k] : BM[key];
    });
    $$('[data-i18n-alt]').forEach(function (el) {
      var k = el.dataset.i18nAlt, key = 'alt:' + k; if (!(key in BM)) BM[key] = el.alt;
      el.alt = lang === 'en' && EN[k] ? EN[k] : BM[key];
    });
    html.lang = lang;
    $$('.lang__btn').forEach(function (b) { var a = b.dataset.lang === lang; b.classList.toggle('is-active', a); b.setAttribute('aria-pressed', a); });
    if (window.A11y) window.A11y.setLang(lang);
    var d = new Date(), loc = lang === 'en' ? 'en-GB' : 'ms-MY';
    $('#year').textContent = d.getFullYear();
    try { localStorage.setItem('samb-lang', lang); } catch (e) { }
  }
  $$('.lang__btn').forEach(function (b) { b.addEventListener('click', function () { setLang(b.dataset.lang); }); });

  /* ================= Main menu ================= */
  var nav = $('#nav'), burger = $('#burger'), header = $('#header'), mq = window.matchMedia('(max-width:1180px)');
  var items = $$('.nav__item.has-sub');
  function closeAll(except) { items.forEach(function (i) { if (i !== except) { i.classList.remove('is-open'); $('.nav__link', i).setAttribute('aria-expanded', 'false'); } }); }
  function toggle(item, force) {
    var open = force != null ? force : !item.classList.contains('is-open');
    if (open) closeAll(item);
    item.classList.toggle('is-open', open);
    $('.nav__link', item).setAttribute('aria-expanded', open);
  }
  items.forEach(function (item) {
    var btn = $('.nav__link', item);
    btn.addEventListener('click', function () { toggle(item); });
    item.addEventListener('mouseenter', function () { if (mq.matches) return; items.forEach(function (i) { clearTimeout(i._t); }); toggle(item, true); });
    item.addEventListener('mouseleave', function () { if (mq.matches) return; item._t = setTimeout(function () { toggle(item, false); }, 180); });
    item.addEventListener('keydown', function (e) {
      if (e.key === 'Escape') { toggle(item, false); btn.focus(); }
      if (e.key === 'ArrowDown' && e.target === btn) { e.preventDefault(); toggle(item, true); var f = $('.sub a', item); if (f) f.focus(); }
    });
    item.addEventListener('focusout', function (e) { if (!mq.matches && !item.contains(e.relatedTarget)) toggle(item, false); });
  });
  document.addEventListener('click', function (e) { if (!e.target.closest('.nav') && !e.target.closest('#burger')) { closeAll(); if (nav.classList.contains('is-open')) setMobile(false); } });

  function placeNav() { nav.style.top = ($('.island').getBoundingClientRect().bottom + 10) + 'px'; }
  function setMobile(open) {
    if (open) placeNav();
    nav.classList.toggle('is-open', open); burger.setAttribute('aria-expanded', open);
  }
  burger.addEventListener('click', function () { setMobile(!nav.classList.contains('is-open')); });
  $$('.nav a[href^="#"]').forEach(function (a) { a.addEventListener('click', function () { setMobile(false); closeAll(); }); });
  mq.addEventListener('change', function () { setMobile(false); closeAll(); nav.style.top = ''; });

  /* ================= Sticky header + to-top ================= */
  var totop = $('#totop');
  function onScroll() {
    var y = window.scrollY;
    header.classList.toggle('is-scrolled', y > 40);
    totop.classList.toggle('show', y > 700);
    if (nav.classList.contains('is-open')) placeNav();
  }
  window.addEventListener('scroll', onScroll, { passive: true }); onScroll();
  totop.addEventListener('click', function () { window.scrollTo({ top: 0 }); $('.skip').focus(); });

  /* ================= Hero slider (arrows) ================= */
  var slides = $$('.hero__slide'), cur = 0, timer, DUR = 7000;
  if (slides.length) {
  function go(n) {
    slides[cur].classList.remove('is-active'); slides[cur].setAttribute('aria-hidden', 'true');
    cur = (n + slides.length) % slides.length;
    slides[cur].classList.add('is-active'); slides[cur].removeAttribute('aria-hidden');
    play();
  }
  function play() { clearTimeout(timer); if (!reduced) timer = setTimeout(function () { go(cur + 1); }, DUR); }
  $('.hero__arrow--prev').addEventListener('click', function () { go(cur - 1); });
  $('.hero__arrow--next').addEventListener('click', function () { go(cur + 1); });
  $('.hero').addEventListener('keydown', function (e) { if (e.key === 'ArrowLeft') go(cur - 1); if (e.key === 'ArrowRight') go(cur + 1); });
  // swipe on touch screens
  var sx = null;
  $('.hero').addEventListener('touchstart', function (e) { sx = e.touches[0].clientX; }, { passive: true });
  $('.hero').addEventListener('touchend', function (e) { if (sx == null) return; var dx = e.changedTouches[0].clientX - sx; if (Math.abs(dx) > 50) go(cur + (dx < 0 ? 1 : -1)); sx = null; });
  play();
  }

  /* ================= Ticker + marquee loops (duplicate content) ================= */
  [$('.ticker__move'), $('.marquee__track')].filter(Boolean).forEach(function (track) {
    $$(':scope > *', track).forEach(function (n) { var c = n.cloneNode(true); c.setAttribute('aria-hidden', 'true'); $$('a', c).forEach(function (a) { a.tabIndex = -1; }); track.appendChild(c); });
  });

  /* ================= Perkhidmatan tabs (WAI-ARIA tabs) ================= */
  var tabs = $$('.hub__tab');
  function selectTab(tab, focus) {
    tabs.forEach(function (t) {
      var on = t === tab, panel = document.getElementById(t.getAttribute('aria-controls'));
      t.classList.toggle('is-active', on); t.setAttribute('aria-selected', on); t.tabIndex = on ? 0 : -1;
      panel.hidden = !on; panel.classList.toggle('is-active', on);
    });
    if (focus) tab.focus();
    if (mqHub.matches) tab.scrollIntoView({ block: 'nearest', inline: 'nearest', behavior: reduced ? 'auto' : 'smooth' });
  }
  var mqHub = window.matchMedia('(max-width:1180px)');
  tabs.forEach(function (t, i) {
    t.addEventListener('click', function () { selectTab(t); });
    t.addEventListener('keydown', function (e) {
      var n = { ArrowDown: 1, ArrowRight: 1, ArrowUp: -1, ArrowLeft: -1 }[e.key];
      if (n) { e.preventDefault(); selectTab(tabs[(i + n + tabs.length) % tabs.length], true); }
      if (e.key === 'Home') { e.preventDefault(); selectTab(tabs[0], true); }
      if (e.key === 'End') { e.preventDefault(); selectTab(tabs[tabs.length - 1], true); }
    });
  });

  /* ================= Count-up stats ================= */
  function countUp(el) {
    var to = parseFloat(el.dataset.count), dec = +(el.dataset.dec || 0), plain = el.hasAttribute('data-plain'), start = performance.now();
    if (reduced) return;
    (function step(now) {
      var k = Math.min(1, (now - start) / 1600), v = to * (1 - Math.pow(1 - k, 3));
      if (plain) v = Math.round(1900 + (to - 1900) * (1 - Math.pow(1 - k, 3)));
      el.textContent = plain ? v : v.toLocaleString('en', { minimumFractionDigits: dec, maximumFractionDigits: dec });
      if (k < 1) requestAnimationFrame(step);
    })(start);
  }

  /* ================= Scroll reveal ================= */
  $$('.reveal').forEach(function (el) {
    var p = el.parentElement;
    var i = [].indexOf.call(p.children, el); el.style.setProperty('--d', (Math.min(i, 6) * 0.08) + 's');
  });
  if ('IntersectionObserver' in window && !reduced) {
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (e) {
        if (!e.isIntersecting) return;
        e.target.classList.add('in'); io.unobserve(e.target);
        $$('[data-count]', e.target).forEach(countUp);
      });
    }, { threshold: 0.15, rootMargin: '0px 0px -40px 0px' });
    $$('.reveal').forEach(function (el) { io.observe(el); });
  } else { $$('.reveal').forEach(function (el) { el.classList.add('in'); }); }

  /* ================= Search ================= */
  var search = $('#search'), q = $('#q'), results = $('#searchResults'), lastFocus;
  function index() {
    var seen = {};
    return $$('.nav a[href]:not(.mega__promo), .hub__link, .footer nav a[href]').filter(function (a) {
      var txt = (a.querySelector('b') || a).textContent.trim(), k = txt + a.href;
      if (!txt || a.getAttribute('href') === '#' || seen[k]) return false; seen[k] = 1; return true;
    }).map(function (a) {
      var group = a.closest('.has-sub'); group = group ? $('.nav__link span', group).textContent : '';
      return { title: (a.querySelector('b') || a).textContent.trim(), href: a.href, group: group };
    });
  }
  function esc(s) { return s.replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function run() {
    var v = q.value.trim().toLowerCase();
    if (!v) { results.innerHTML = ''; return; }
    var hits = index().filter(function (x) { return x.title.toLowerCase().indexOf(v) > -1; }).slice(0, 8);
    results.innerHTML = hits.length ? hits.map(function (h) {
      var i = h.title.toLowerCase().indexOf(v), tt = esc(h.title.slice(0, i)) + '<mark>' + esc(h.title.slice(i, i + v.length)) + '</mark>' + esc(h.title.slice(i + v.length));
      return '<li><a href="' + h.href + '"><span>' + tt + '</span><small>' + esc(h.group) + '</small></a></li>';
    }).join('') : '<li class="search__empty">' + esc(t('noResult')) + '</li>';
  }
  function openSearch() { lastFocus = document.activeElement; search.hidden = false; document.body.style.overflow = 'hidden'; setTimeout(function () { q.focus(); }, 30); }
  function closeSearch() { search.hidden = true; document.body.style.overflow = ''; if (lastFocus) lastFocus.focus(); }
  $$('[data-search-open]').forEach(function (b) { b.addEventListener('click', openSearch); });
  $$('[data-search-close]').forEach(function (b) { b.addEventListener('click', closeSearch); });
  search.addEventListener('click', function (e) { if (e.target === search) closeSearch(); });
  q.addEventListener('input', run);
  $$('.search__chips button').forEach(function (b) { b.addEventListener('click', function () { q.value = b.textContent; run(); q.focus(); }); });
  document.addEventListener('keydown', function (e) {
    if (!search.hidden) {
      if (e.key === 'Escape') closeSearch();
      if (e.key === 'Tab') {
        var f = $$('button, input, a[href]', search).filter(function (x) { return x.offsetParent; }), first = f[0], last = f[f.length - 1];
        if (e.shiftKey && document.activeElement === first) { e.preventDefault(); last.focus(); }
        else if (!e.shiftKey && document.activeElement === last) { e.preventDefault(); first.focus(); }
      }
    } else if (e.key === '/' && !/input|textarea/i.test(document.activeElement.tagName)) { e.preventDefault(); openSearch(); }
  });

  /* ================= Init ================= */
  setLang(lang);
  window.addEventListener('load', function () { if (window.A11y) window.A11y.setLang(lang); });
})();
