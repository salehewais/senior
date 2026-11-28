(function () {
  const G = window.ATHIR_GUIDE || (window.ATHIR_GUIDE = {});

  function assetBase() {
    return (G.nav && G.nav.pathDepth()) || ( /\/lessons\//.test(location.pathname) ? '..' : '.');
  }

  /* —— Theme —— */
  function getTheme() {
    return localStorage.getItem('athir-guide-theme') || 'light';
  }
  function applyTheme(theme) {
    document.documentElement.setAttribute('data-theme', theme);
    localStorage.setItem('athir-guide-theme', theme);
    document.querySelectorAll('[data-theme-toggle]').forEach((btn) => {
      btn.textContent = theme === 'dark' ? 'وضع فاتح' : 'وضع داكن';
      btn.setAttribute('aria-label', theme === 'dark' ? 'التبديل للوضع الفاتح' : 'التبديل للوضع الداكن');
    });
  }
  function toggleTheme() {
    applyTheme(getTheme() === 'dark' ? 'light' : 'dark');
  }

  /* —— Mobile sidebar —— */
  function setupSidebarToggle() {
    const toggle = document.querySelector('[data-menu-toggle]');
    const backdrop = document.querySelector('[data-sidebar-backdrop]');
    function close() {
      document.body.classList.remove('sidebar-open');
    }
    function open() {
      document.body.classList.add('sidebar-open');
    }
    if (toggle) {
      toggle.addEventListener('click', () => {
        document.body.classList.toggle('sidebar-open');
      });
    }
    if (backdrop) backdrop.addEventListener('click', close);
    document.addEventListener('keydown', (e) => {
      if (e.key === 'Escape') close();
    });
    document.querySelectorAll('.sidebar a').forEach((a) => {
      a.addEventListener('click', close);
    });
  }

  /* —— TOC from h2 —— */
  function buildToc() {
    const toc = document.querySelector('[data-toc]');
    const root = document.querySelector('main.lesson, main.page-content');
    if (!toc || !root) return;
    const headings = [...root.querySelectorAll('h2[id]')].filter(
      (h) => !h.closest('[data-toc]')
    );
    if (!headings.length) {
      toc.hidden = true;
      return;
    }
    const ol = document.createElement('ol');
    headings.forEach((h) => {
      const li = document.createElement('li');
      const a = document.createElement('a');
      a.href = '#' + h.id;
      a.textContent = h.textContent;
      li.appendChild(a);
      ol.appendChild(li);
    });
    toc.appendChild(ol);
  }

  /* —— Code blocks: copy + toolbar —— */
  function enhanceCodeBlocks() {
    document.querySelectorAll('pre > code').forEach((code) => {
      const pre = code.parentElement;
      if (pre.parentElement && pre.parentElement.classList.contains('code-block')) return;
      const wrap = document.createElement('div');
      wrap.className = 'code-block';
      const toolbar = document.createElement('div');
      toolbar.className = 'code-toolbar';
      const lang = (code.className.match(/language-(\w+)/) || [, 'code'])[1];
      const label = document.createElement('span');
      label.textContent = lang;
      const btn = document.createElement('button');
      btn.type = 'button';
      btn.className = 'copy-btn';
      btn.textContent = 'Copy';
      btn.addEventListener('click', async () => {
        try {
          await navigator.clipboard.writeText(code.textContent || '');
          btn.textContent = 'Copied';
          setTimeout(() => (btn.textContent = 'Copy'), 1400);
        } catch (_) {
          btn.textContent = 'Failed';
          setTimeout(() => (btn.textContent = 'Copy'), 1400);
        }
      });
      toolbar.appendChild(label);
      toolbar.appendChild(btn);
      pre.parentNode.insertBefore(wrap, pre);
      wrap.appendChild(toolbar);
      wrap.appendChild(pre);
    });
  }

  /* —— Quizzes —— */
  function setupQuizzes() {
    document.querySelectorAll('.quiz').forEach((quiz) => {
      const btn = quiz.querySelector('.reveal-btn');
      if (!btn) return;
      btn.addEventListener('click', () => {
        quiz.classList.toggle('revealed');
        btn.textContent = quiz.classList.contains('revealed') ? 'إخفاء الإجابة' : 'أظهر الإجابة';
      });
    });
  }

  /* —— Show/hide code toggles —— */
  function setupCodeToggles() {
    document.querySelectorAll('[data-toggle-code]').forEach((btn) => {
      const targetSel = btn.getAttribute('data-toggle-code');
      const target = document.querySelector(targetSel);
      if (!target) return;
      btn.addEventListener('click', () => {
        const hidden = target.hasAttribute('hidden');
        if (hidden) {
          target.removeAttribute('hidden');
          btn.textContent = btn.dataset.hideLabel || 'إخفاء الكود';
        } else {
          target.setAttribute('hidden', '');
          btn.textContent = btn.dataset.showLabel || 'أظهر الكود';
        }
      });
    });
  }

  /* —— Global search overlay —— */
  function searchCorpus() {
    const lessons = (G.nav && G.nav.lessons) || G.lessons || [];
    const extras = (G.nav && G.nav.extraPages) || G.extraPages || [];
    const items = lessons.map((l) => ({
      title: l.title,
      subtitle: l.titleEn,
      excerpt: l.excerpt,
      keywords: l.keywords,
      href: G.nav.resolve(l.file),
      type: 'lesson',
    }));
    extras.forEach((p) => {
      items.push({
        title: p.title,
        subtitle: p.titleEn,
        excerpt: '',
        keywords: p.titleEn,
        href: G.nav.resolve(p.file),
        type: 'page',
      });
    });
    // Also index current page headings / paragraphs lightly
    document.querySelectorAll('main h2, main h3, main p, main li').forEach((el) => {
      const text = (el.textContent || '').trim();
      if (text.length < 12 || text.length > 220) return;
      items.push({
        title: text.slice(0, 80),
        subtitle: 'في الصفحة الحالية',
        excerpt: text,
        keywords: text,
        href: el.id ? '#' + el.id : '#main',
        type: 'local',
      });
    });
    return items;
  }

  function openSearch() {
    const overlay = document.querySelector('[data-search-overlay]');
    if (!overlay) return;
    overlay.classList.add('open');
    const input = overlay.querySelector('input');
    if (input) {
      input.value = '';
      input.focus();
      renderSearchResults('');
    }
  }
  function closeSearch() {
    const overlay = document.querySelector('[data-search-overlay]');
    if (overlay) overlay.classList.remove('open');
  }
  function renderSearchResults(q) {
    const list = document.querySelector('[data-search-results]');
    if (!list) return;
    const query = (q || '').trim().toLowerCase();
    const items = searchCorpus();
    const matched = !query
      ? items.filter((i) => i.type === 'lesson').slice(0, 12)
      : items
          .filter((i) => {
            const hay = (i.title + ' ' + i.subtitle + ' ' + i.excerpt + ' ' + i.keywords).toLowerCase();
            return hay.includes(query);
          })
          .slice(0, 30);
    if (!matched.length) {
      list.innerHTML = '<li class="search-empty">لا توجد نتائج</li>';
      return;
    }
    list.innerHTML = matched
      .map(
        (i, idx) =>
          '<li aria-selected="' +
          (idx === 0 ? 'true' : 'false') +
          '"><a href="' +
          i.href +
          '"><div class="result-title">' +
          escapeHtml(i.title) +
          '</div><div class="result-excerpt">' +
          escapeHtml(i.subtitle || i.excerpt || '') +
          '</div></a></li>'
      )
      .join('');
  }
  function escapeHtml(s) {
    return String(s)
      .replace(/&/g, '&amp;')
      .replace(/</g, '&lt;')
      .replace(/>/g, '&gt;')
      .replace(/"/g, '&quot;');
  }
  function setupSearch() {
    document.querySelectorAll('[data-open-search]').forEach((btn) => {
      btn.addEventListener('click', openSearch);
    });
    const overlay = document.querySelector('[data-search-overlay]');
    if (!overlay) return;
    overlay.addEventListener('click', (e) => {
      if (e.target === overlay) closeSearch();
    });
    const input = overlay.querySelector('input');
    if (input) {
      input.addEventListener('input', (e) => renderSearchResults(e.target.value));
      input.addEventListener('keydown', (e) => {
        if (e.key === 'Escape') closeSearch();
        if (e.key === 'Enter') {
          const first = overlay.querySelector('[data-search-results] a');
          if (first) {
            closeSearch();
            first.click();
          }
        }
      });
    }
    document.addEventListener('keydown', (e) => {
      if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === 'k') {
        e.preventDefault();
        openSearch();
      }
    });
  }

  /* —— Mermaid —— */
  function initMermaid() {
    if (typeof mermaid === 'undefined') {
      document.querySelectorAll('.mermaid').forEach((el) => {
        if (el.dataset.fallback) return;
        el.dataset.fallback = '1';
        const note = document.createElement('p');
        note.className = 'callout warn';
        note.innerHTML =
          '<strong class="callout-title">Mermaid غير محمّل</strong> الرسم يحتاج اتصال إنترنت لتحميل مكتبة Mermaid من CDN. الكود المصدري للرسم موجود في المصدر أدناه.';
        el.parentNode.insertBefore(note, el);
      });
      return;
    }
    const theme = getTheme() === 'dark' ? 'dark' : 'neutral';
    mermaid.initialize({
      startOnLoad: false,
      theme,
      securityLevel: 'loose',
      fontFamily: 'Cairo, sans-serif',
    });
    mermaid.run({ querySelector: '.mermaid' }).catch(() => {});
  }

  /* —— Prism —— */
  function initPrism() {
    if (window.Prism && Prism.highlightAll) {
      Prism.highlightAll();
    }
  }

  /* —— Checklist page persistence —— */
  function setupChecklistPage() {
    document.querySelectorAll('[data-checklist-item]').forEach((input) => {
      const key = 'athir-guide-check:' + input.getAttribute('data-checklist-item');
      input.checked = localStorage.getItem(key) === '1';
      input.addEventListener('change', () => {
        localStorage.setItem(key, input.checked ? '1' : '0');
      });
    });
  }

  G.ui = {
    applyTheme,
    toggleTheme,
    openSearch,
    closeSearch,
    getTheme,
    assetBase,
  };

  // Apply theme ASAP to avoid flash
  applyTheme(getTheme());

  document.addEventListener('DOMContentLoaded', () => {
    document.querySelectorAll('[data-theme-toggle]').forEach((btn) => {
      btn.addEventListener('click', toggleTheme);
    });
    setupSidebarToggle();
    buildToc();
    enhanceCodeBlocks();
    setupQuizzes();
    setupCodeToggles();
    setupSearch();
    setupChecklistPage();
    initPrism();
    initMermaid();
  });
})();
