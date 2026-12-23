/* sovereign-design-system
   1. Entrance: below-the-fold items ease in once as they scroll into view (items already visible are left alone, so
      nothing flashes). Without JS, or with reduced motion, everything is simply visible.
   2. Parallax: when an image is uploaded and parallax is on, the background image drifts against the scroll.
   All DOM queries start from the module root. */
(function () {
  'use strict';

  var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  function initReveal(root) {
    if (reduce || !('IntersectionObserver' in window)) { return; }
    var vh = window.innerHeight || document.documentElement.clientHeight;
    var items = root.querySelectorAll('[data-reveal]');
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) {
          entry.target.classList.remove('is-pending');
          io.unobserve(entry.target);
        }
      });
    }, { rootMargin: '0px 0px -8% 0px', threshold: 0.05 });
    Array.prototype.forEach.call(items, function (el) {
      if (el.getBoundingClientRect().top < vh * 0.92) { return; }
      el.classList.add('is-pending');
      io.observe(el);
    });
  }

  function initParallax(root) {
    if (reduce || root.getAttribute('data-parallax') !== 'true') { return; }
    var layer = root.querySelector('.sovereign-design-system__bg-image');
    if (!layer) { return; }
    var strength = parseFloat(getComputedStyle(root).getPropertyValue('--sovereign-design-system-parallax')) || 15;
    var visible = false;
    var ticking = false;

    function update() {
      ticking = false;
      var rect = root.getBoundingClientRect();
      var vh = window.innerHeight || document.documentElement.clientHeight;
      /* progress: -1 when the section's centre is one half-travel above the viewport centre, +1 when below. */
      var progress = (rect.top + rect.height / 2 - vh / 2) / (vh / 2 + rect.height / 2);
      progress = Math.max(-1, Math.min(1, progress));
      var extent = rect.height * (strength / 100); /* matches the layer's overscan in module.css */
      layer.style.transform = 'translate3d(0,' + (progress * extent * -1).toFixed(1) + 'px,0)';
    }
    function request() {
      if (visible && !ticking) { ticking = true; window.requestAnimationFrame(update); }
    }

    if ('IntersectionObserver' in window) {
      new IntersectionObserver(function (entries) {
        visible = entries[0].isIntersecting;
        request();
      }, { rootMargin: '100px 0px' }).observe(root);
    } else { visible = true; }
    window.addEventListener('scroll', request, { passive: true });
    window.addEventListener('resize', request);
    update();
  }

  /* Orphan guard for browsers without text-wrap: pretty: bind the last two words of each text block with a non-breaking space. */
  function initOrphans(root) {
    if (window.CSS && CSS.supports && CSS.supports('text-wrap', 'pretty')) { return; }
    var sel = '.sovereign-design-system__lead, .sovereign-design-system__card-name, .sovereign-design-system__card-description, ' +
      '.sovereign-design-system__hub-description, .sovereign-design-system__benefit-lead-in, .sovereign-design-system__benefit-body, ' +
      '.sovereign-design-system__callout-body p, .sovereign-design-system__cta-label';
    Array.prototype.forEach.call(root.querySelectorAll(sel), function (el) {
      if (el.children.length) { return; }
      var t = el.textContent.trim();
      if (t.split(/\s+/).length < 3) { return; }
      el.textContent = t.replace(/\s+(\S+)$/, '\u00A0$1');
    });
  }

  function init() {
    Array.prototype.forEach.call(document.querySelectorAll('.sovereign-design-system'), function (root) {
      initOrphans(root);
      initReveal(root);
      initParallax(root);
    });
  }

  if (document.readyState === 'loading') { document.addEventListener('DOMContentLoaded', init); } else { init(); }
})();
