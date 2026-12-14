// Mobile menu
(function () {
  var btn = document.querySelector('.nav-toggle');
  var nav = document.getElementById('site-nav');
  if (!btn || !nav) return;
  btn.addEventListener('click', function () {
    var open = nav.classList.toggle('open');
    btn.setAttribute('aria-expanded', open ? 'true' : 'false');
  });
})();

// Publication search and type filter
(function () {
  var input = document.getElementById('pub-search');
  if (!input) return;
  var chips = document.querySelectorAll('.chip');
  var items = Array.prototype.slice.call(document.querySelectorAll('.pub'));
  var years = document.querySelectorAll('.pub-year');
  var empty = document.getElementById('pub-empty');
  var type = 'all';

  items.forEach(function (li) { li._text = li.textContent.toLowerCase(); });

  function apply() {
    var words = input.value.toLowerCase().split(/\s+/).filter(Boolean);
    var shown = 0;
    items.forEach(function (li) {
      var ok = (type === 'all' || li.dataset.type === type) &&
        words.every(function (w) { return li._text.indexOf(w) !== -1; });
      li.hidden = !ok;
      if (ok) shown++;
    });
    years.forEach(function (sec) {
      sec.hidden = !sec.querySelector('.pub:not([hidden])');
    });
    empty.hidden = shown !== 0;
  }

  input.addEventListener('input', apply);
  chips.forEach(function (c) {
    c.addEventListener('click', function () {
      chips.forEach(function (x) { x.classList.remove('active'); });
      c.classList.add('active');
      type = c.dataset.type;
      apply();
    });
  });
})();
