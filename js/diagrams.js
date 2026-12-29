(() => {
  'use strict';
  const root = document.documentElement;
  const preference = window.matchMedia('(prefers-reduced-motion: reduce)');
  const controls = document.querySelectorAll('[data-motion-button]');
  let saved = null;
  try { saved = localStorage.getItem('kl-motion'); } catch {}
  function updateMotion() {
    const off = preference.matches || saved === 'off';
    root.dataset.motion = off ? 'off' : 'on';
    controls.forEach(button => {
      const en = root.lang === 'en';
      const label = off ? (en ? 'Play animations' : 'Activer les animations') :
                          (en ? 'Pause animations' : 'Suspendre les animations');
      button.hidden = preference.matches;
      button.setAttribute('aria-label', label);
      button.title = label;
    });
  }
  controls.forEach(button => button.addEventListener('click', () => {
    saved = root.dataset.motion === 'off' ? 'on' : 'off';
    try { localStorage.setItem('kl-motion',saved); } catch {}
    updateMotion();
  }));
  function translate() {
    document.querySelectorAll('.interactive-diagram [data-label-fr]').forEach(e =>
      e.setAttribute('aria-label',root.lang === 'en' ? e.dataset.labelEn : e.dataset.labelFr));
    updateMotion();
  }
  translate();
  new MutationObserver(translate).observe(root,{attributes:true,attributeFilter:['lang']});
  preference.addEventListener?.('change', updateMotion);
  const buses = {ups:'12',motor:'8',office:'13'};
  document.querySelectorAll('.interactive-diagram').forEach(diagram => {
    diagram.querySelector('.line-tools').hidden = false;
    const routes = diagram.querySelectorAll('button[data-route]');
    routes.forEach(button => button.addEventListener('click', () => {
      const route = button.dataset.route;
      diagram.dataset.active = route;
      routes.forEach(b => b.setAttribute('aria-pressed',String(b===button)));
      diagram.querySelectorAll('[data-result]').forEach(n => n.hidden = n.dataset.result !== route);
      diagram.querySelector('.route-label b').textContent = buses[route];
    }));
    const braking = diagram.querySelectorAll('button[data-braking]');
    braking.forEach(button => button.addEventListener('click', () => {
      const mode = button.dataset.braking;
      diagram.dataset.brake = mode;
      braking.forEach(item => item.setAttribute('aria-pressed',String(item===button)));
      diagram.querySelectorAll('[data-effect]').forEach(p => p.hidden = p.dataset.effect !== mode);
    }));
    diagram.querySelectorAll('[data-run]').forEach(button => button.addEventListener('click', () => {
      const on = button.dataset.run;
      diagram.dataset.running = on;
      diagram.querySelectorAll('[data-state]').forEach(n => n.hidden = n.dataset.state !== on);
    }));
  });
  if ('IntersectionObserver' in window) {
    const observer = new IntersectionObserver(items => {
      for (const item of items) item.target.classList.toggle('out-of-view', !item.isIntersecting);
    }, {rootMargin:'90px'});
    document.querySelectorAll('.interactive-diagram,.scope-art,.tools-strip,.footer-wave,.signal-overlay')
      .forEach(element => observer.observe(element));
  }
})();
