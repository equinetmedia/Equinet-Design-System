/* built-for-growth-cards: background image parallax.
   Moves each .built-for-growth-cards__bg[data-parallax] layer on scroll so the image
   travels slower than the content. Does nothing for reduced-motion visitors or on
   phones (the layer is hidden there). The layer is oversized in CSS, so its edges
   never show. */
(function () {
  'use strict';

  var layers = document.querySelectorAll('.built-for-growth-cards__bg[data-parallax]');
  if (!layers.length) return;

  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)');
  var phone = window.matchMedia('(max-width: 767px)');
  var items = [];
  var ticking = false;

  function update() {
    ticking = false;
    var vh = window.innerHeight || document.documentElement.clientHeight;
    for (var i = 0; i < items.length; i++) {
      var it = items[i];
      if (!it.visible) continue;
      if (reduce.matches || phone.matches) {
        it.layer.style.transform = '';
        continue;
      }
      var rect = it.section.getBoundingClientRect();
      var travel = (it.layer.offsetHeight - rect.height) / 2;          // spare image above and below
      var progress = ((rect.top + rect.height / 2) - vh / 2) / ((vh + rect.height) / 2);
      progress = Math.max(-1, Math.min(1, progress));                  // 1 = entering, -1 = leaving
      it.layer.style.transform = 'translate3d(0,' + (-progress * travel).toFixed(1) + 'px,0)';
    }
  }

  function request() {
    if (!ticking) {
      ticking = true;
      window.requestAnimationFrame(update);
    }
  }

  Array.prototype.forEach.call(layers, function (layer) {
    items.push({ layer: layer, section: layer.parentNode, visible: !('IntersectionObserver' in window) });
  });

  if ('IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        for (var i = 0; i < items.length; i++) {
          if (items[i].section === e.target) items[i].visible = e.isIntersecting;
        }
      });
      request();
    }, { rootMargin: '100px 0px' });
    items.forEach(function (it) { io.observe(it.section); });
  }

  window.addEventListener('scroll', request, { passive: true });
  window.addEventListener('resize', request);
  if (reduce.addEventListener) {
    reduce.addEventListener('change', request);
    phone.addEventListener('change', request);
  }
  request();
})();
