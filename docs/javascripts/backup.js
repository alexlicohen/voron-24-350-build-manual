/* Progress backup (Home, `.progress-backup`): the ticks live only in this
 * browser's localStorage, which a browser may clear. Save them to a file, load
 * them back here or on another device. Covers progress.js's step ticks, the plate
 * board and the gate calculators' saved numbers. */
(function () {
  'use strict';
  var PREFIXES = ['voron-progress', 'plate-board:', 'gate-calc:'];
  var LAST = 'voron-backup:last';
  var APP = 'voron-manual-progress';

  function ours(key) {
    return PREFIXES.some(function (p) { return key.indexOf(p) === 0; });
  }

  function collect() {
    var items = {};
    try {
      for (var i = 0; i < localStorage.length; i++) {
        var key = localStorage.key(i);
        if (key && ours(key)) items[key] = localStorage.getItem(key);
      }
    } catch (e) { /* private mode */ }
    return items;
  }

  function tickCount(items) {
    var n = 0;
    Object.keys(items).forEach(function (key) {
      if (key.indexOf('voron-progress:ch:') !== 0) return;
      try {
        var state = JSON.parse(items[key]) || {};
        Object.keys(state).forEach(function (id) { if (state[id]) n++; });
      } catch (e) { /* not JSON */ }
    });
    return n;
  }

  function button(label, onClick) {
    var b = document.createElement('button');
    b.type = 'button';
    b.className = 'progress-reset';
    b.textContent = label;
    b.addEventListener('click', onClick);
    return b;
  }

  function mountOne(box) {
    if (box.getAttribute('data-mounted')) return;
    box.setAttribute('data-mounted', '1');

    var status = document.createElement('p');
    status.className = 'progress-backup__status';
    var note = document.createElement('p');
    note.className = 'progress-backup__note';

    function refresh(message) {
      var items = collect();
      var last = null;
      try { last = localStorage.getItem(LAST); } catch (e) { /* private mode */ }
      status.textContent = tickCount(items) + ' steps ticked on this device. ' +
        (last ? 'Last saved to a file: ' + last + '.' : 'Never saved to a file.') +
        (message ? ' ' + message : '');
    }

    function save() {
      var items = collect();
      var day = new Date().toISOString().slice(0, 10);
      var payload = JSON.stringify({ app: APP, version: 1, saved: new Date().toISOString(),
                                     items: items }, null, 1);
      var url = URL.createObjectURL(new Blob([payload], { type: 'application/json' }));
      var a = document.createElement('a');
      a.href = url;
      a.download = 'voron-progress-' + day + '.json';
      document.body.appendChild(a);
      a.click();
      document.body.removeChild(a);
      setTimeout(function () { URL.revokeObjectURL(url); }, 1000);
      try { localStorage.setItem(LAST, day); } catch (e) { /* private mode */ }
      if (navigator.storage && navigator.storage.persist) {
        navigator.storage.persist().then(persisted, function () {});
      }
      refresh('Saved ' + Object.keys(items).length + ' entries.');
    }

    function load(file) {
      var reader = new FileReader();
      reader.onload = function () {
        var data;
        try { data = JSON.parse(reader.result); } catch (e) { data = null; }
        var items = data && data.app === APP && data.items;
        var keys = items ? Object.keys(items).filter(function (k) {
          return ours(k) && typeof items[k] === 'string';
        }) : [];
        if (!keys.length) { refresh('That file holds no progress from this manual.'); return; }
        var picked = {};
        keys.forEach(function (k) { picked[k] = items[k]; });
        var when = String(data.saved || '').slice(0, 10) || 'an unknown date';
        if (!window.confirm('Replace the progress on this device with the ' + tickCount(picked) +
                            ' ticked steps saved on ' + when + '?')) return;
        try {
          Object.keys(collect()).forEach(function (k) { localStorage.removeItem(k); });
          keys.forEach(function (k) { localStorage.setItem(k, items[k]); });
        } catch (e) { refresh('This browser refused to store the progress.'); return; }
        refresh('Loaded the file saved on ' + when + '.');
      };
      reader.readAsText(file);
    }

    function persisted(yes) {
      note.textContent = yes
        ? 'This browser has agreed to keep the ticks.'
        : 'This browser may clear the ticks if the manual is not opened for a while. ' +
          'Add the manual to the Home Screen, and save a file now and then.';
    }

    var picker = document.createElement('input');
    picker.type = 'file';
    picker.accept = '.json,application/json';
    picker.hidden = true;
    picker.addEventListener('change', function () {
      if (picker.files && picker.files[0]) load(picker.files[0]);
      picker.value = '';
    });

    var row = document.createElement('p');
    row.className = 'chapter-bulk';
    row.appendChild(button('Save progress to a file', save));
    row.appendChild(button('Load progress from a file', function () { picker.click(); }));
    box.appendChild(status);
    box.appendChild(row);
    box.appendChild(picker);
    box.appendChild(note);
    refresh();
    if (navigator.storage && navigator.storage.persisted) {
      navigator.storage.persisted().then(persisted, function () {});
    }
  }

  function mount() {
    document.querySelectorAll('.progress-backup').forEach(mountOne);
  }

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', mount);
  else mount();
  if (typeof document$ !== 'undefined' && document$.subscribe) document$.subscribe(mount);
})();
