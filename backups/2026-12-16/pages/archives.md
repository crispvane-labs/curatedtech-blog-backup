---
title: "Archives"
published: "2026-12-11T08:13:02.546+11:00"
updated: "2026-12-11T08:35:38.390+11:00"
url: "https://www.curatedtech.au/p/archives.html"
---
<div class="ct-dir-wrap" id="ct-archives-dir">
  <div class="ct-dir-toolbar" role="search" aria-label="Search blog archives">
    <input id="ct-dir-search" class="ct-dir-input" type="search" placeholder="Search archives (e.g. December 2026)..." aria-label="Search archives" />
    <button id="ct-dir-search-btn" class="ct-dir-btn ct-dir-btn-primary" type="button">Search</button>
  </div>
  <p id="ct-dir-meta" class="ct-dir-meta">Loading archives...</p>
  <div class="ct-dir-table-wrap">
    <table class="ct-dir-table">
      <thead>
        <tr>
          <th scope="col">Month / Year</th>
          <th scope="col" class="ct-dir-num">Posts</th>
        </tr>
      </thead>
      <tbody id="ct-dir-tbody"></tbody>
    </table>
  </div>
  <nav id="ct-dir-pager" class="ct-dir-pager" aria-label="Archives pagination"></nav>
</div>
<script>
(function() {
  var PAGE_SIZE = 12;
  var searchInput = document.getElementById('ct-dir-search');
  var searchBtn = document.getElementById('ct-dir-search-btn');
  var tbody = document.getElementById('ct-dir-tbody');
  var metaEl = document.getElementById('ct-dir-meta');
  var pagerEl = document.getElementById('ct-dir-pager');
  var wrapEl = document.getElementById('ct-archives-dir');
  var allRows = [];
  var currentPage = 1;

  var rawPath = location.pathname || '/';
  var langMatch = rawPath.match(/^\/(en|zh-hans|zh-hant)(\/.*)?$/);
  var langPrefix = langMatch ? '/' + langMatch[1] : '';

  function esc(s) {
    return String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
  }

  function render() {
    var q = (searchInput.value || '').trim().toLowerCase();
    var filtered = q
      ? allRows.filter(function(r) {
          return (r.label + ' ' + r.key + ' ' + r.year).toLowerCase().indexOf(q) !== -1;
        })
      : allRows;

    var totalPages = Math.max(1, Math.ceil(filtered.length / PAGE_SIZE));
    if (currentPage > totalPages) currentPage = totalPages;
    if (currentPage < 1) currentPage = 1;

    if (!filtered.length) {
      tbody.innerHTML = '<tr><td colspan="2" class="ct-dir-empty">No matching archive months found.</td></tr>';
      metaEl.textContent = 'Showing 0 of ' + allRows.length + ' archive months';
      pagerEl.innerHTML = '';
      return;
    }

    var start = (currentPage - 1) * PAGE_SIZE;
    var pageRows = filtered.slice(start, start + PAGE_SIZE);
    var html = '';
    pageRows.forEach(function(r) {
      var href = langPrefix ? (langPrefix + r.url) : r.url;
      html += '<tr><td><a href="' + esc(href) + '">' + esc(r.label) + '</a></td><td class="ct-dir-num">' + r.count + '</td></tr>';
    });
    tbody.innerHTML = html;
    metaEl.textContent = 'Showing ' + (start + 1) + '\u2013' + (start + pageRows.length) + ' of ' + filtered.length + ' archive months (12 per page)';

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
    var months = ['January','February','March','April','May','June','July','August','September','October','November','December'];
    return fetch('/feeds/posts/summary?alt=json&max-results=500')
      .then(function(r) { return r.ok ? r.json() : null; })
      .then(function(d) {
        var map = {};
        ((d && d.feed && d.feed.entry) || []).forEach(function(e) {
          var pub = (e.published && e.published.$t) || '';
          var m = pub.match(/^(\d{4})-(\d{2})/);
          if (!m) return;
          var key = m[1] + '-' + m[2];
          if (!map[key]) {
            var mo = parseInt(m[2], 10);
            map[key] = { key: key, year: parseInt(m[1], 10), month: mo, label: (months[mo - 1] || m[2]) + ' ' + m[1], url: '/' + m[1] + '/' + m[2] + '/', count: 0 };
          }
          map[key].count += 1;
        });
        return Object.keys(map).sort().reverse().map(function(k) { return map[k]; });
      });
  }

  fetch('/api/directory')
    .then(function(r) { return r.ok ? r.json() : null; })
    .then(function(data) {
      if (data && Array.isArray(data.archives) && data.archives.length) {
        allRows = data.archives;
        render();
      } else {
        return loadFromFeedFallback().then(function(rows) { allRows = rows || []; render(); });
      }
    })
    .catch(function() {
      loadFromFeedFallback().then(function(rows) { allRows = rows || []; render(); }).catch(function() {
        metaEl.textContent = 'Unable to load archives right now.';
      });
    });

  function onSearch() { currentPage = 1; render(); }
  searchBtn.addEventListener('click', onSearch);
  searchInput.addEventListener('input', onSearch);
  searchInput.addEventListener('keydown', function(e) { if (e.key === 'Enter') { e.preventDefault(); onSearch(); } });
})();
</script>
