(function () {
  const G = window.ATHIR_GUIDE || (window.ATHIR_GUIDE = {});
  const lessons = G.lessons || [];
  const extraPages = G.extraPages || [];

  function pathDepth() {
    // lessons/* → need ../ ; root pages → .
    const path = window.location.pathname.replace(/\\/g, '/');
    return /\/lessons\//.test(path) || /lessons\/[^/]+\.html$/i.test(path) ? '..' : '.';
  }

  function resolve(file) {
    const base = pathDepth();
    if (file.startsWith('lessons/')) {
      return base === '..' ? file.replace(/^lessons\//, '') : file;
    }
    return base === '..' ? '../' + file : file;
  }

  function currentFile() {
    const parts = window.location.pathname.replace(/\\/g, '/').split('/');
    const name = parts[parts.length - 1] || 'index.html';
    if (/\/lessons\//.test(window.location.pathname) || document.body.dataset.pageType === 'lesson') {
      return 'lessons/' + name;
    }
    return name;
  }

  function getProgress() {
    try {
      return JSON.parse(localStorage.getItem('athir-guide-progress') || '{}');
    } catch (_) {
      return {};
    }
  }

  function setProgress(map) {
    localStorage.setItem('athir-guide-progress', JSON.stringify(map));
  }

  function markComplete(lessonId, done) {
    const map = getProgress();
    if (done) map[lessonId] = true;
    else delete map[lessonId];
    setProgress(map);
    renderProgress();
    renderSidebarActive();
  }

  function completedCount() {
    const map = getProgress();
    return lessons.filter((l) => map[l.id]).length;
  }

  function renderProgress() {
    const done = completedCount();
    const total = lessons.length;
    const pct = total ? Math.round((done / total) * 100) : 0;
    document.querySelectorAll('[data-progress-count]').forEach((el) => {
      el.textContent = done + ' / ' + total;
    });
    document.querySelectorAll('[data-progress-bar]').forEach((el) => {
      el.style.width = pct + '%';
    });
    document.querySelectorAll('[data-progress-pct]').forEach((el) => {
      el.textContent = pct + '%';
    });
  }

  function renderSidebar() {
    const list = document.querySelector('[data-lesson-list]');
    if (!list) return;
    const progress = getProgress();
    const current = currentFile();
    list.innerHTML = lessons
      .map((l) => {
        const href = resolve(l.file);
        const active = current === l.file ? ' active' : '';
        const done = progress[l.id] ? ' done' : '';
        return (
          '<li><a class="' +
          active.trim() +
          done +
          '" href="' +
          href +
          '" data-lesson-id="' +
          l.id +
          '">' +
          '<span class="num">' +
          l.id +
          '</span><span class="label">' +
          l.title +
          '</span></a></li>'
        );
      })
      .join('');

    const extra = document.querySelector('[data-extra-list]');
    if (extra) {
      const home = resolve('index.html');
      let html =
        '<li><a class="' +
        (current === 'index.html' ? 'active' : '') +
        '" href="' +
        home +
        '">الصفحة الرئيسية</a></li>';
      html += extraPages
        .map((p) => {
          const href = resolve(p.file);
          const active = current === p.file ? ' active' : '';
          return (
            '<li><a class="' +
            active.trim() +
            '" href="' +
            href +
            '">' +
            p.title +
            '</a></li>'
          );
        })
        .join('');
      extra.innerHTML = html;
    }
  }

  function renderSidebarActive() {
    const progress = getProgress();
    document.querySelectorAll('[data-lesson-list] a[data-lesson-id]').forEach((a) => {
      const id = a.getAttribute('data-lesson-id');
      a.classList.toggle('done', !!progress[id]);
    });
  }

  function renderPrevNext() {
    const footer = document.querySelector('[data-lesson-nav]');
    if (!footer) return;
    const current = currentFile();
    const idx = lessons.findIndex((l) => l.file === current);
    if (idx < 0) {
      footer.innerHTML = '';
      return;
    }
    const prev = idx > 0 ? lessons[idx - 1] : null;
    const next = idx < lessons.length - 1 ? lessons[idx + 1] : null;
    let html = '';
    if (prev) {
      html +=
        '<a class="prev" href="' +
        resolve(prev.file) +
        '"><span>الدرس السابق</span><strong>' +
        prev.title +
        '</strong></a>';
    } else {
      html += '<span></span>';
    }
    if (next) {
      html +=
        '<a class="next" href="' +
        resolve(next.file) +
        '"><span>الدرس التالي</span><strong>' +
        next.title +
        '</strong></a>';
    }
    footer.innerHTML = html;
  }

  function wireCompleteCheckbox() {
    const box = document.querySelector('[data-complete-lesson]');
    if (!box) return;
    const id = document.body.dataset.lessonId;
    if (!id) return;
    const progress = getProgress();
    box.checked = !!progress[id];
    box.addEventListener('change', () => markComplete(id, box.checked));
  }

  function filterSidebar(q) {
    const query = (q || '').trim().toLowerCase();
    document.querySelectorAll('[data-lesson-list] li').forEach((li, i) => {
      const lesson = lessons[i];
      if (!lesson) return;
      const hay =
        (lesson.title + ' ' + lesson.titleEn + ' ' + lesson.keywords + ' ' + lesson.excerpt).toLowerCase();
      li.style.display = !query || hay.includes(query) ? '' : 'none';
    });
  }

  G.nav = {
    pathDepth,
    resolve,
    currentFile,
    getProgress,
    markComplete,
    completedCount,
    renderSidebar,
    renderProgress,
    renderPrevNext,
    filterSidebar,
    lessons,
    extraPages,
  };

  document.addEventListener('DOMContentLoaded', () => {
    renderSidebar();
    renderProgress();
    renderPrevNext();
    wireCompleteCheckbox();
    const sideSearch = document.querySelector('[data-sidebar-search]');
    if (sideSearch) {
      sideSearch.addEventListener('input', (e) => filterSidebar(e.target.value));
    }
  });
})();
