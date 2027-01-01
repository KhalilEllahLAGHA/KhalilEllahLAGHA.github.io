/* Khalil Portfolio · vanilla JS
   i18n FR/EN · theme toggle · mobile nav · scroll reveal · scrollspy */
(function () {
  'use strict';

  var d = document;
  var root = d.documentElement;

  var store = {
    get: function (k) { try { return localStorage.getItem(k); } catch (e) { return null; } },
    set: function (k, v) { try { localStorage.setItem(k, v); } catch (e) { } }
  };

  /* ==================== i18n ==================== */

  var TITLES = {
    fr: 'Khalil Portfolio | Électrotechnique et systèmes d’énergie électrique',
    en: 'Khalil Portfolio | Electrical engineering and power systems'
  };
  /* Per-page overrides: a page may define
     window.PAGE_TITLES / PAGE_EN / PAGE_CV before this script loads. */
  if (window.PAGE_TITLES) { TITLES = Object.assign({}, TITLES, window.PAGE_TITLES); }

  var EN = {
    'm1.grade': '15.43',
    'pemfc.meta': 'GIPSA-lab · Research internship',
    'pemfc.h': 'PEM fuel cell modelling and control',
    'pemfc.p': 'I studied cell voltages in a PEM fuel cell stack and simulated PI control of the stack current through a boost converter.',
    'pemfc.metric': '10 cells',
    'pemfc.metric.label': 'PEM fuel cell stack',
    'pemfc.report': 'Internship report',
    'proj.measurements': 'Measurements',
    'contact.heading': 'Get in touch about my projects',
    'p7.metric.label': 'theory, calculations & measurements',
    'p7.metric': '3 experiments',
    'p8.metric.label': 'understanding every calculation step',
    'p8.metric': 'No toolbox',
    'p8.meta': 'MATLAB · Collaborative lab',
    'p6.metric.label': 'current & speed',
    'p6.metric': '2 loops',
    'p6.meta': 'ENP Algiers · Simulink / Simscape',
    'p2.metric.label': 'a machine-sizing workflow',
    'p2.metric': 'Winding → flux',
    'p1.metric.label': 'buses in the test networks',
    'p1.metric': '3–118',
    'p3.metric.label': 'settling within ±10 rpm',
    'p3.metric': '52–95 ms',
    'p3.meta': 'Python · MATLAB / Simulink',
    'proj.additional': 'Industrial automation',
    'filter.ai': 'Artificial intelligence',
    'filter.control': 'Control',
    'filter.power': 'Energy & machines',
    'filter.all': 'All',
    'proj.kind.bench': 'Bench measurement',
    'proj.kind.application': 'Application',
    'proj.kind.simulation': 'Simulation',
    'proj.report': 'PDF report',
    'proj.intro': 'Ten projects exploring energy conversion, machines, power grids and AI. Open a project to follow the method, the results and their limits.',
    'focus.field': 'Electrical engineering and power systems',
    'focus.intro': 'My work focuses on power electronics, electrical grids and motor control.',
    'focus.projects': 'Selected projects',
    'focus.gallery': 'Choose a field or explore the diagrams and results directly.',
    'proj.overline': 'Selected work',
    'cta.projects': 'Explore my projects',
    'hero.scroll': 'Explore further ↓',
    'hero.focus3': 'Power grids & AI',
    'hero.focus2': 'Motor control',
    'hero.side.note': 'Code, plots and reports: every project explains the process.',
    'hero.proof.projects': 'projects to explore',
    'hero.proof.rank': 'M1 EEA cohort rank',
    'hero.portrait.title': 'From theory to the system.',
    'hero.portrait.label': 'Electrical energy · Control · Simulation',
    'hero.line3': 'Control energy.',
    'hero.line2': 'Model.',
    'hero.line1': 'Understand.',
    'skip': 'Skip to content', 'person.name': 'Khalil Lagha',
    'nav.home': 'Home', 'nav.about': 'About', 'nav.edu': 'Education', 'nav.exp': 'Experience',
    'nav.proj': 'Projects', 'nav.skills': 'Skills', 'nav.docs': 'Documents', 'nav.contact': 'Contact',
    'hero.tagline': 'M2 CSEE student at Université Grenoble Alpes.',
    'hero.subline': 'From power electronics to motor control: I connect models, simulations and experiments to understand electrical energy systems.',
    'chip1': 'Power electronics', 'chip2': 'EV / powertrain', 'chip3': 'Electrical grids', 'chip4': 'AI applied to power systems',
    'cta.contact': 'Contact me',
    'cta.cv': 'View my CV',
    'cta.cvshort': 'View my CV',
    'docs.cv.title': 'Electrical engineering CV',
    'docs.cv.info': 'Education, internships and engineering projects · English PDF · 2 pages',
    'docs.cv.action': 'Download CV',
    'hero.work': 'Authorized to work in France',
    'about.title': 'About',
    'about.p1': 'After completing four years at École Nationale Polytechnique in Algiers, I joined Université Grenoble Alpes to specialise in electrical energy systems. I like to start with a practical question, build a model and check it against measurements or an independent simulation.',
    'stat1v': '2nd', 'stat1l': 'out of 20 in M1 EEA (UGA)', 'stat2l': 'M1 annual average', 'stat3l': 'English',
    'edu.title': 'Education',
    'e1.h': 'M2 CSEE — Electrical Energy Systems Design', 'e1.badge': 'In progress',
    'e2.p': 'Ranked 2nd out of 20 with an annual average of 15.43/20. Awarded the distinction “Bien”.',
    'e2.att': 'Official ranking certificate — 2nd of 20',
    'e2.reussite': 'Degree award certificate — with honours (mention Bien)',
    'e3.h': 'Engineering programme in Electrical Engineering',
    'e3.p': 'Completed four of five years, including two preparatory years and two years of electrical engineering, before starting my master’s degree in Grenoble.',
    'e3.concours': 'National competitive exam — success certificate (2023)',
    'e4.h': 'Baccalauréat in Mathematics', 'e4.p': 'Highest honours (mention Très Bien) — 16,93/20.',
    'exp.title': 'Experience',
    'x1.date': 'April – July 2026', 'x1.role': 'Research intern in modelling and control',
    'x1.p1': 'I modelled a ten-cell PEM fuel cell stack in MATLAB and Simulink. I also compared an empirical model with voltages measured on seven cells during one experiment.',
    'x1.p2': 'I implemented a PI controller in simulation to regulate stack current through a boost converter.',
    'x2.date': 'July – August 2025', 'x2.role': 'Industrial placement',
    'x2.p1': 'I wrote technical summaries on directional drilling and completed the NEST and SIPP safety courses.',
    'x2.cert': 'NEST & SIPP HSE certificate',
    'x3.date': 'Dec 2023 and Aug–Sep 2024', 'x3.role': 'Power electronics and automation intern',
    'x3.p1': 'I studied transformer-rectifiers and drew electrical schematics in EPLAN.',
    'x3.p2': 'I helped design a monitoring interface in Siemens TIA Portal using the ladder logic written by my supervisor.',
    'x3.cert1': 'Certificate for 16–30 December 2023',
    'x3.cert2': 'Certificate for 25 August–26 September 2024',
    'x4.date': '2024', 'x4.role': 'Power Distribution Intern (Observation)',
    'x4.p1': 'I studied the power distribution chain and observed equipment at a medium-to-low-voltage substation.',
    'x4.report': 'Internship report — power grids',
    'proj.title': 'Ideas, put to the test.', 'proj.flag': 'Flagship project', 'proj.explore': 'Explore the project',
    'p1.meta': 'MATLAB · Individual project', 'p1.h': 'Power grid analysis',
    'p1.p': 'I built a MATLAB app to compare three power flow algorithms on test networks ranging from 3 to 118 buses.',
    'p1.t3': 'Transient stability',
    'p1.r2': 'Project report',
    'repo.soon': '· soon',
    'repo.soon2': 'soon',
    'files.label': 'View the files',
    'p2.meta': 'Python / PyQt · Team project', 'p2.h': 'Winding & magnetic flux',
    'p2.p': 'I helped build a team application that generates a stator winding and computes its magnetic field using a reluctance network.',
    'p2.t2': 'Reluctance networks',
    'p3.h': 'Field-oriented control of an induction motor',
    'p3.p': 'I compared three simulations of field-oriented control for a 5 kW motor, from a Python model to a switched IGBT inverter in Simscape Electrical.',
    'p3.r1': 'Project report',
    'p6.h': 'Cascade control of a DC motor',
    'p6.p': 'The speed loop sets the current reference. The inner loop adjusts the firing angle of the thyristor bridge.',
    'p6.r1': 'Project report',
    'p6.t1': 'DC motor',
    'p4.h': 'Siemens STEP 7 automation', 'p4.p': 'HMI and Ladder program for a machine start/stop cycle, in simulation.',
    'p7.meta': 'ENP · Collaborative labs',
    'p7.h': 'Rectification and filtering on the bench',
    'p7.p': 'I compared oscilloscope traces with simulated rectifier waveforms and studied current smoothing.',
    'p7.t1': 'Rectification',
    'p7.r1': 'Three-phase diode rectifier',
    'p7.r2': 'Single-phase semi-controlled bridge',
    'p7.r3': 'Smoothing and commutation',
    'p8.r1': 'Lab report',
    'p8.h': 'Backpropagation in MATLAB',
    'p8.p': 'I compared a step-by-step implementation of backpropagation with a vectorised version written without a machine learning library.',
    'p8.t1': 'Backpropagation',
    'p8.t2': 'Neural networks',
    'skills.title': 'Skills',
    'sk.hint': 'Open a subject to see the tools and methods I use.',
    'sk.d1': 'Power conversion — practical experience',
    'sk.d1.detail': 'Topologies studied and used in projects or internships: buck, boost, three-phase rectification, two-level voltage-source inverters, PWM and SVPWM. Modelling and simulation in MATLAB/Simulink.',
    'sk.d2': 'Power conversion for the electrical grid',
    'sk.d3': 'Power electronics for machine control',
    'sk.d4': 'Electrical machines & transformers',
    'sk.d5': 'Power system analysis, transient stability',
    'sk.d5.detail': 'From admittance and impedance matrices to load flow and transient stability.',
    'sk.d5.t1': 'Y/Z matrices', 'sk.d5.t3': 'Transient stability',
    'sk.d6': 'Control engineering',
    'sk.d6.detail': 'Practice: PI/PID and cascaded loops. Control-theory knowledge: LQR, observers and Kalman filtering.',
    'sk.d6.t3': 'Kalman filter', 'sk.d6.t4': 'Observers',
    'sk.d7': 'Industrial automation (PLC, HMI/SCADA)',
    'sk.d7.detail': 'At EURL Lagha, I contributed to a monitoring interface in Siemens TIA Portal. I wrote the ladder logic for a separate STEP 7 simulation project.',
    'sk.d8': 'AI — foundations & laboratory work',
    'sk.sw': 'Software', 'sk.lc': 'Languages & certification',
    'sk.fr': 'French', 'sk.en': 'English', 'sk.ar': 'Arabic', 'sk.arlvl': 'native',
    'sk.cert': 'SLB · NEST & SIPP L2 · July 2025',
    'sk.soft': 'Soft skills',
    'sk.soft1': 'Fast learner',
    'sk.soft2': 'Teamwork',
    'sk.soft3': 'Problem solving',
    'sk.soft4': 'Rigorous',
    'sk.soft5': 'Organized',
    'sk.assoc': 'Student involvement',
    'docs.title': 'Documents',
    'docs.intro': 'CVs, academic transcript and recommendation letters.',
    'docs.transcript.h': 'Academic transcript',
    'docs.transcript.p': 'Baccalauréat, preparatory classes and engineering programme — École Nationale Polytechnique d\'Alger.',
    'docs.rec1.h': 'Recommendation letter — Dr Y. Benmahamed',
    'docs.rec1.p': 'Research faculty, Electrical Engineering Research Laboratory, ENP Algiers.',
    'docs.rec2.h': 'Recommendation letter — Prof. Madjid Teguar',
    'docs.rec2.p': 'Director of the Electrical Engineering Research Laboratory, ENP Algiers.',
    'docs.rec3.h': 'Recommendation letter — Prof. I. Saadaoui',
    'docs.rec3.p': 'Head of department, preparatory classes, ENP Algiers.',
    'contact.title': 'Contact',
    'contact.mail': 'Email me'
  };
  if (window.PAGE_EN) { Object.assign(EN, window.PAGE_EN); }

  var CVP = Object.assign({
    designFr: 'cv/CV_Lagha_Khalil_Genie_Electrique_Detaille_FR.pdf?v=922246dc8a26', designEn: 'cv/CV_Khalil_Lagha_Electrical_Engineering_Detailed_EN.pdf?v=47d2ba1609ac'
  }, window.PAGE_CV || {});

  var EN_ARIA = { 'aria.nav': 'Main navigation', 'aria.menu': 'Menu', 'aria.chips': 'Areas of interest', 'aria.scroll': 'Scroll to About', 'aria.top': 'Back to top', 'aria.brand': 'Khalil Portfolio — home', 'aria.profile': 'Profile at a glance', 'aria.filters': 'Filter projects' };

  /* Capture French strings from the DOM so we can switch back. */
  var FR = {}, FR_ARIA = {};
  var i18nEls = d.querySelectorAll('[data-i18n]');
  var ariaEls = d.querySelectorAll('[data-i18n-aria]');
  i18nEls.forEach(function (el) {
    var k = el.getAttribute('data-i18n');
    if (!(k in FR)) { FR[k] = el.textContent; }
  });
  ariaEls.forEach(function (el) {
    var k = el.getAttribute('data-i18n-aria');
    if (!(k in FR_ARIA)) { FR_ARIA[k] = el.getAttribute('aria-label'); }
  });

  var DICT = { fr: FR, en: EN };
  var DICT_ARIA = { fr: FR_ARIA, en: EN_ARIA };
  var descriptions = {
    fr: d.querySelector('meta[name="description"]').content,
    en: 'Portfolio of Khalil Lagha, an M2 CSEE student at Université Grenoble Alpes. Projects in power electronics, power grids and motor control.'
  };

  function setLang(lang) {
    var dict = DICT[lang], aria = DICT_ARIA[lang];
    i18nEls.forEach(function (el) {
      var s = dict[el.getAttribute('data-i18n')];
      if (s != null) { el.textContent = s; }
    });
    ariaEls.forEach(function (el) {
      var s = aria[el.getAttribute('data-i18n-aria')];
      if (s != null) { el.setAttribute('aria-label', s); }
    });
    d.querySelectorAll('[data-fr-alt]').forEach(function (img) {
      img.alt = img.getAttribute(lang === 'en' ? 'data-en-alt' : 'data-fr-alt');
    });
    d.querySelectorAll('[data-fr-label]').forEach(function (a) {
      a.setAttribute('aria-label', a.getAttribute(lang === 'en' ? 'data-en-label' : 'data-fr-label'));
    });
    root.lang = lang;
    updateFilterStatus();
    d.title = TITLES[lang];
    d.querySelector('meta[name="description"]').content = descriptions[lang];
    d.querySelector('meta[property="og:title"]').content = TITLES[lang];
    d.querySelector('meta[property="og:description"]').content = descriptions[lang];
    d.querySelector('meta[property="og:locale"]').content = lang === 'fr' ? 'fr_FR' : 'en_US';
    d.querySelector('meta[property="og:locale:alternate"]').content = lang === 'fr' ? 'en_US' : 'fr_FR';
    /* Every CV link follows the current language. */
    d.querySelectorAll('.js-cv-design').forEach(function (a) {
      a.setAttribute('href', lang === 'fr' ? CVP.designFr : CVP.designEn);
      a.setAttribute('hreflang', lang);
    });
    /* Report PDFs follow the displayed language (each link carries both paths). */
    d.querySelectorAll('.js-doc').forEach(function (a) {
      var href = a.getAttribute(lang === 'fr' ? 'data-fr' : 'data-en');
      if (href) { a.setAttribute('href', href); }
    });
    d.querySelectorAll('.lang-toggle').forEach(function (b) {
      b.textContent = lang === 'fr' ? 'EN' : 'FR';
      b.setAttribute('aria-label', lang === 'fr' ? 'Switch to English' : 'Passer en français');
    });
    store.set('kl-lang', lang);
    applyThemeLabels();
  }

  d.querySelectorAll('.lang-toggle').forEach(function (b) {
    b.addEventListener('click', function () {
      setLang(root.lang === 'fr' ? 'en' : 'fr');
    });
  });

  /* ==================== Theme ==================== */

  var THEME_LABELS = {
    fr: { toLight: 'Basculer en thème clair', toDark: 'Basculer en thème sombre' },
    en: { toLight: 'Switch to light theme', toDark: 'Switch to dark theme' }
  };

  function applyThemeLabels() {
    var t = root.dataset.theme || 'dark';
    var L = THEME_LABELS[root.lang === 'en' ? 'en' : 'fr'];
    d.querySelectorAll('.theme-toggle').forEach(function (b) {
      b.setAttribute('aria-label', t === 'dark' ? L.toLight : L.toDark);
      b.setAttribute('aria-pressed', String(t === 'dark'));
    });
  }

  function setTheme(t) {
    root.dataset.theme = t;
    store.set('kl-theme', t);
    applyThemeLabels();
  }

  d.querySelectorAll('.theme-toggle').forEach(function (b) {
    b.addEventListener('click', function () {
      setTheme(root.dataset.theme === 'dark' ? 'light' : 'dark');
    });
  });

  /* ==================== Mobile nav ==================== */

  var burger = d.querySelector('.burger');
  var nav = d.getElementById('site-nav');

  function closeNav() {
    nav.classList.remove('open');
    burger.setAttribute('aria-expanded', 'false');
  }

  if (burger && nav) {
    burger.addEventListener('click', function () {
      var open = nav.classList.toggle('open');
      burger.setAttribute('aria-expanded', String(open));
    });
    nav.addEventListener('click', function (e) {
      if (e.target.closest('a')) { closeNav(); }
    });
    d.addEventListener('keydown', function (e) {
      if (e.key === 'Escape') { closeNav(); }
    });
    d.addEventListener('click', function (e) {
      if (!nav.contains(e.target) && !burger.contains(e.target)) { closeNav(); }
    });
    window.addEventListener('resize', function () {
      if (window.matchMedia('(min-width: 1051px)').matches) { closeNav(); }
    });
  }

  /* ==================== Scroll reveal ==================== */

  var reduced = root.dataset.motion === 'off' || (window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches);
  var revealEls = d.querySelectorAll('.reveal');

  if (reduced || !('IntersectionObserver' in window)) {
    revealEls.forEach(function (el) { el.classList.add('in'); });
  } else {
    root.classList.add('js-reveal-ready');
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) {
          entry.target.classList.add('in');
          io.unobserve(entry.target);
        }
      });
    }, { threshold: 0, rootMargin: '0px 0px 100px 0px' });
    revealEls.forEach(function (el) { io.observe(el); });
  }

  /* ==================== Scrollspy ==================== */

  var navLinks = {};
  d.querySelectorAll('.nav a[href^="#"]').forEach(function (a) {
    navLinks[a.getAttribute('href').slice(1)] = a;
  });
  var sections = d.querySelectorAll('main section[id]');

  if ('IntersectionObserver' in window && sections.length) {
    var spy = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) {
          Object.keys(navLinks).forEach(function (id) {
            navLinks[id].removeAttribute('aria-current');
          });
          var link = navLinks[entry.target.id];
          if (link) { link.setAttribute('aria-current', 'true'); }
        }
      });
    }, { rootMargin: '-40% 0px -55% 0px' });
    sections.forEach(function (s) { spy.observe(s); });
  }

  /* ==================== Scroll progress + back to top ==================== */

  var progress = d.querySelector('.scroll-progress span');
  var toTop = d.querySelector('.to-top');
  var shelf = d.querySelector('.report-shelf');
  var ticking = false;

  function onScroll() {
    if (ticking) { return; }
    ticking = true;
    requestAnimationFrame(function () {
      var doc = d.documentElement;
      var max = doc.scrollHeight - doc.clientHeight;
      var y = window.scrollY || doc.scrollTop || 0;
      if (progress) { progress.style.transform = 'scaleX(' + (max > 0 ? y / max : 0) + ')'; }
      if (toTop) {
        var shelfBox = shelf && shelf.open ? shelf.getBoundingClientRect() : null;
        var overlaps = shelfBox && shelfBox.right > doc.clientWidth - 68 && shelfBox.top < doc.clientHeight - 14 && shelfBox.bottom > doc.clientHeight - 74;
        toTop.classList.toggle('show', y > 600 && !overlaps);
      }
      ticking = false;
    });
  }
  window.addEventListener('scroll', onScroll, { passive: true });
  if (shelf) { shelf.addEventListener('toggle', onScroll); }
  window.addEventListener('resize', onScroll, {passive:true});
  onScroll();

  /* Menu and disclosure controls work with keyboard, touch and pointer. */
  d.querySelectorAll('.project-files').forEach(function (item) {
    item.addEventListener('toggle',function () {
      if (!item.open) return;
      d.querySelectorAll('.project-files[open]').forEach(function (other) {
        if (item !== other) other.open = false;
      });
    });
    item.addEventListener('keydown',function (e) {
      if (e.key === 'Escape') { item.open = false; item.querySelector('summary').focus(); }
    });
  });
  d.addEventListener('click',function (e) {
    d.querySelectorAll('.project-files[open]').forEach(function (item) {
      if (!item.contains(e.target)) item.open = false;
    });
  });

  /* ==================== Skill domain expand/collapse ==================== */

  d.querySelectorAll('.sd-toggle').forEach(function (btn) {
    btn.closest('.sd').querySelector('.sd-panel').hidden = true;
    btn.addEventListener('click', function () {
      var li = btn.closest('.sd');
      var open = li.classList.toggle('is-open');
      li.querySelector('.sd-panel').hidden = !open;
      btn.setAttribute('aria-expanded', String(open));
    });
  });

  /* ==================== Staggered reveals ==================== */

  ['.cards', '.stat-cards', '.skill-grid', '.timeline'].forEach(function (sel) {
    d.querySelectorAll(sel).forEach(function (group) {
      for (var i = 0; i < group.children.length; i++) {
        group.children[i].style.setProperty('--rd', Math.min(i, 7) * 70 + 'ms');
      }
    });
  });

  /* ==================== Misc ==================== */

  var yearEl = d.getElementById('year');
  if (yearEl) { yearEl.textContent = String(new Date().getFullYear()); }

  /* ==================== Project discovery ==================== */
  var filterButtons = d.querySelectorAll('.project-filter');
  var projectCards = d.querySelectorAll('.project-card');
  var filterStatus = d.querySelector('.project-filter-status');
  var activeFilter = 'all';
  function updateFilterStatus() {
    if (!filterStatus) { return; }
    d.querySelector('.project-grid').dataset.filter = activeFilter;
    d.querySelector('.filter-count').textContent = String(projectCards.length).padStart(2,'0');
    var count = Array.from(projectCards).filter(function (card) { return !card.hidden; }).length;
    filterStatus.textContent = root.lang === 'en'
      ? (count === 1 ? '1 project shown' : count + ' projects shown')
      : (count === 1 ? '1 projet affiché' : count + ' projets affichés');
  }
  if (filterButtons.length) {
    d.querySelector('.project-filters').hidden = false;
    filterButtons.forEach(function (button) {
      button.addEventListener('click', function () {
        activeFilter = button.dataset.filter;
        filterButtons.forEach(function (b) { b.setAttribute('aria-pressed', String(b === button)); });
        projectCards.forEach(function (card) {
          card.hidden = activeFilter !== 'all' && card.dataset.category.split(' ').indexOf(activeFilter) === -1;
          if (!card.hidden) { card.classList.add('in'); }
          else { const f=card.querySelector('.project-files'); if(f) f.open=false; }
        });
        updateFilterStatus();
        onScroll();
      });
    });
    updateFilterStatus();
  }

  function revealAnchor() {
    var id = location.hash.slice(1);
    var target = id && d.getElementById(id);
    if (target && target.matches('.project-card') && target.hidden) {
      d.querySelector('.project-filter[data-filter="all"]').click();
      target.scrollIntoView({block:'start'});
    }
  }
  window.addEventListener('hashchange', revealAnchor);
  window.addEventListener('pageshow', revealAnchor);

  /* ==================== Init ==================== */

  var savedLang = store.get('kl-lang');
  if (savedLang === 'en') { setLang('en'); } else { applyThemeLabels(); }
})();
