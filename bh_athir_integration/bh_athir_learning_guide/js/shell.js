/**
 * Injects common chrome (sidebar + topbar + search overlay).
 * Content in <main> remains in HTML for progressive enhancement.
 */
(function () {
  function base() {
    return /\/lessons\//.test(location.pathname) || document.body.dataset.pageType === 'lesson'
      ? '..'
      : '.';
  }

  function inject() {
    const b = base();
    const pageTitle = document.body.dataset.pageTitle || document.title || 'Athir Guide';

    const sidebarHost = document.querySelector('[data-inject-sidebar]');
    if (sidebarHost) {
      sidebarHost.innerHTML =
        '<aside class="sidebar" id="sidebar">' +
        '<div class="sidebar-brand">' +
        '<a class="brand-mark" href="' + b + '/index.html">' +
        '<span class="brand-badge">AI</span>' +
        '<span>Athir Learning Guide</span>' +
        '</a>' +
        '<p class="brand-sub">دليل تفاعلي لـ Odoo 19 · bh_athir_integration<br>من الكود الفعلي فقط</p>' +
        '</div>' +
        '<div class="sidebar-search">' +
        '<input type="search" placeholder="تصفية الدروس..." data-sidebar-search aria-label="تصفية الدروس">' +
        '</div>' +
        '<div class="progress-wrap">' +
        '<div class="progress-label"><span>التقدّم</span><span class="ltr" data-progress-count>0 / 17</span></div>' +
        '<div class="progress-bar"><span data-progress-bar></span></div>' +
        '</div>' +
        '<div class="nav-section-title">الدروس</div>' +
        '<ul class="lesson-nav-list" data-lesson-list></ul>' +
        '<div class="nav-section-title">مراجع</div>' +
        '<ul class="extra-nav-list" data-extra-list></ul>' +
        '<div class="sidebar-footer">Odoo 19 · LGPL-3 · AlMajal Tech<br>لا يعدّل ملفات الـ addon الأصلية</div>' +
        '</aside>';
    }

    const topbarHost = document.querySelector('[data-inject-topbar]');
    if (topbarHost) {
      topbarHost.innerHTML =
        '<header class="topbar">' +
        '<button type="button" class="menu-toggle" data-menu-toggle aria-label="القائمة">☰</button>' +
        '<div class="topbar-title">' + pageTitle + '</div>' +
        '<div class="topbar-actions">' +
        '<button type="button" class="icon-btn" data-open-search title="Ctrl+K">بحث</button>' +
        '<button type="button" class="icon-btn" data-theme-toggle>وضع داكن</button>' +
        '</div>' +
        '</header>';
    }

    if (!document.querySelector('[data-search-overlay]')) {
      const overlay = document.createElement('div');
      overlay.className = 'search-overlay';
      overlay.setAttribute('data-search-overlay', '');
      overlay.innerHTML =
        '<div class="search-panel" role="dialog" aria-label="بحث">' +
        '<input type="search" placeholder="ابحث في العناوين والمحتوى..." aria-label="بحث">' +
        '<ul class="search-results" data-search-results></ul>' +
        '</div>';
      document.body.appendChild(overlay);
    }

    if (!document.querySelector('[data-sidebar-backdrop]')) {
      const bd = document.createElement('div');
      bd.className = 'sidebar-backdrop';
      bd.setAttribute('data-sidebar-backdrop', '');
      document.body.appendChild(bd);
    }
  }

  // Scripts are placed after shell hosts in the body — inject immediately.
  inject();
})();
