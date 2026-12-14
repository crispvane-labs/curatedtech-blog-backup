---
title: "Labels"
published: "2026-12-11T08:17:37.774+11:00"
updated: "2026-12-11T08:36:11.780+11:00"
url: "https://www.curatedtech.au/p/labels.html"
---
<div class="ct-dir-wrap" id="ct-labels-dir">
  <div class="ct-dir-toolbar" role="search" aria-label="Search and sort blog labels">
    <input id="ct-dir-search" class="ct-dir-input" type="search" placeholder="Search labels..." aria-label="Search labels" />
    <button id="ct-dir-search-btn" class="ct-dir-btn ct-dir-btn-primary" type="button">Search</button>
    <button id="ct-dir-sort-btn" class="ct-dir-btn ct-dir-btn-secondary" type="button" aria-label="Sort labels by latest post recency">Sort: Most Recent &#8595;</button>
  </div>
  <p id="ct-dir-meta" class="ct-dir-meta">Loading labels...</p>
  <div class="ct-dir-table-wrap">
    <table class="ct-dir-table">
      <thead>
        <tr>
          <th scope="col">Label</th>
          <th scope="col" class="ct-dir-num">Posts</th>
          <th scope="col" class="ct-dir-date">Latest Post</th>
        </tr>
      </thead>
      <tbody id="ct-dir-tbody"></tbody>
    </table>
  </div>
  <nav id="ct-dir-pager" class="ct-dir-pager" aria-label="Labels pagination"></nav>
</div>
<script>
(function() {
  var PAGE_SIZE = 10;
  var searchInput = document.getElementById('ct-dir-search');
  var searchBtn = document.getElementById('ct-dir-search-btn');
  var sortBtn = document.getElementById('ct-dir-sort-btn');
  var tbody = document.getElementById('ct-dir-tbody');
  var metaEl = document.getElementById('ct-dir-meta');
  var pagerEl = document.getElementById('ct-dir-pager');
  var wrapEl = document.getElementById('ct-labels-dir');
  var allRows = [];
  var currentPage = 1;
  var sortModes = [
    { key: 'recent_desc', label: 'Sort: Most Recent \u2193' },
    { key: 'recent_asc', label: 'Sort: Oldest First \u2191' },
    { key: 'alpha_asc', label: 'Sort: A\u2013Z' }
  ];
  var sortIdx = 0;

  var rawPath = location.pathname || '/';
  var langMatch = rawPath.match(/^\/(en|zh-hans|zh-hant)(\/.*)?$/);
  var langPrefix = langMatch ? '/' + langMatch[1] : '';

  function esc(s) {
    return String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
  }

  function formatDate(iso) {
    if (!iso) return '\u2014';
    var d = new Date(iso);
    if (isNaN(d.getTime())) return iso.slice(0, 10);
    return d.toLocaleDateString('en-AU', { day: 'numeric', month: 'short', year: 'numeric' });
  }

  function render() {
    var q = (searchInput.value || '').trim().toLowerCase();
    var rows = q
      ? allRows.filter(function(r) { return (r.name || '').toLowerCase().indexOf(q) !== -1; })
      : allRows.slice();

    var mode = sortModes[sortIdx].key;
    rows.sort(function(a, b) {
      if (mode === 'recent_desc') {
        var cmp = (b.latestPublished || '').localeCompare(a.latestPublished || '');
        return cmp !== 0 ? cmp : a.name.localeCompare(b.name);
      }
      if (mode === 'recent_asc') {
        var cmp2 = (a.latestPublished || '').localeCompare(b.latestPublished || '');
        return cmp2 !== 0 ? cmp2 : a.name.localeCompare(b.name);
      }
      return a.name.localeCompare(b.name);
    });

    sortBtn.textContent = sortModes[sortIdx].label;

    var totalPages = Math.max(1, Math.ceil(rows.length / PAGE_SIZE));
    if (currentPage > totalPages) currentPage = totalPages;
    if (currentPage < 1) currentPage = 1;

    if (!rows.length) {
      tbody.innerHTML = '<tr><td colspan="3" class="ct-dir-empty">No matching labels found.</td></tr>';
      metaEl.textContent = 'Showing 0 of ' + allRows.length + ' labels';
      pagerEl.innerHTML = '';
      return;
    }

    var start = (currentPage - 1) * PAGE_SIZE;
    var pageRows = rows.slice(start, start + PAGE_SIZE);
    var html = '';
    pageRows.forEach(function(r) {
      var href = langPrefix ? (langPrefix + r.url) : r.url;
      html += '<tr><td><a href="' + esc(href) + '">' + esc(r.name) + '</a></td><td class="ct-dir-num">' + r.count + '</td><td class="ct-dir-date">' + esc(formatDate(r.latestPublished)) + '</td></tr>';
    });
    tbody.innerHTML = html;
    metaEl.textContent = 'Showing ' + (start + 1) + '\u2013' + (start + pageRows.length) + ' of ' + rows.length + ' labels (10 per page)';

    pagerEl.innerHTML =
      '<button type="button" class="ct-dir-btn ct-dir-btn-secondary" id="ct-dir-prev"' + (currentPage <= 1 ? ' disabled' : '') + '>&#8592; Previous</button>' +
      '<span class="ct-dir-page-info">Page ' + currentPage + ' of ' + totalPages + '</span>' +
      '<button type="button" class="ct-dir-btn ct-dir-btn-secondary" id="ct-dir-next"' + (currentPage >= totalPages ? ' disabled' : '') + '>Next &#8594;</button>';

    var prevBtn = document.getElementById('ct-dir-prev');
    var nextBtn = document.getElementById('ct-dir-next');
    if (prevBtn) prevBtn.addEventListener('click', function() { if (currentPage > 1) { currentPage--; render(); if (wrapEl && wrapEl.scrollIntoView) wrapEl.scrollIntoView({ behavior: 'smooth', block: 'start' }); } });
    if (nextBtn) nextBtn.addEventListener('click', function() { if (currentPage < totalPages) { currentPage++; render(); if (wrapEl && wrapEl.scrollIntoView) wrapEl.scrollIntoView({ behavior: 'smooth', block: 'start' }); } });
  }

  function loadFromFeedFallback() {
    return fetch('/feeds/posts/summary?alt=json&max-results=500')
      .then(function(r) { return r.ok ? r.json() : null; })
      .then(function(d) {
        var map = {};
        ((d && d.feed && d.feed.entry) || []).forEach(function(e) {
          var pub = (e.published && e.published.$t) || '';
          (e.category || []).forEach(function(c) {
            var name = c && c.term ? String(c.term).trim() : '';
            if (!name) return;
            if (!map[name]) {
              map[name] = { name: name, url: '/search/label/' + encodeURIComponent(name), count: 0, latestPublished: pub };
            }
            map[name].count += 1;
            if (pub > map[name].latestPublished) map[name].latestPublished = pub;
          });
        });
        return Object.keys(map).map(function(k) { return map[k]; });
      });
  }

  fetch('/api/directory')
    .then(function(r) { return r.ok ? r.json() : null; })
    .then(function(data) {
      if (data && Array.isArray(data.labels) && data.labels.length) {
        allRows = data.labels;
        render();
      } else {
        return loadFromFeedFallback().then(function(rows) { allRows = rows || []; render(); });
      }
    })
    .catch(function() {
      loadFromFeedFallback().then(function(rows) { allRows = rows || []; render(); }).catch(function() {
        metaEl.textContent = 'Unable to load labels right now.';
      });
    });

  function onSearch() { currentPage = 1; render(); }
  searchBtn.addEventListener('click', onSearch);
  searchInput.addEventListener('input', onSearch);
  searchInput.addEventListener('keydown', function(e) { if (e.key === 'Enter') { e.preventDefault(); onSearch(); } });
  sortBtn.addEventListener('click', function() {
    sortIdx = (sortIdx + 1) % sortModes.length;
    currentPage = 1;
    render();
  });
})();
</script>
