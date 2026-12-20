(() => {
  const viewNames = {
    home: 'Tổng quan', study: 'Học tập', practice: 'Luyện tập',
    assignments: 'Bài tập', library: 'Thư viện', exams: 'Bộ đề',
    reports: 'Báo cáo', settings: 'Cài đặt'
  };
  let returnFocus = null;
  let modalWasOpen = false;

  function syncNavigation(view) {
    document.querySelectorAll('.nav-item[data-view]').forEach((item) => {
      const selected = item.dataset.view === view;
      item.setAttribute('aria-current', selected ? 'page' : 'false');
    });
    document.querySelectorAll('.view').forEach((section) => {
      const selected = section.id === `view-${view}`;
      section.toggleAttribute('hidden', !selected);
      section.classList.toggle('active-view', selected);
      const heading = section.querySelector('h1');
      if (heading) {
        heading.id = `heading-${section.id.replace('view-', '')}`;
        section.setAttribute('aria-labelledby', heading.id);
      }
    });
    const active = document.getElementById(`view-${view}`);
    active?.querySelector('h1')?.setAttribute('tabindex', '-1');
    document.title = `${viewNames[view] || 'Học Triết'} · Học Triết`;
  }

  document.addEventListener('click', (event) => {
    const nav = event.target.closest('.nav-item[data-view]');
    if (nav) {
      syncNavigation(nav.dataset.view);
      requestAnimationFrame(() => document.querySelector(`#view-${nav.dataset.view} h1`)?.focus());
      return;
    }

    const card = event.target.closest('.chapter-card[data-chapter]');
    if (card && !event.target.closest('button, a')) {
      card.setAttribute('role', 'link');
      card.setAttribute('tabindex', '0');
    }

    const lessonTrigger = event.target.closest('[data-action="open-lesson"], [data-action="continue"], .lesson-list-row');
    if (lessonTrigger) returnFocus = lessonTrigger;

    const theme = event.target.closest('[data-theme-choice]');
    if (theme) {
      document.querySelectorAll('[data-theme-choice]').forEach((item) => {
        item.setAttribute('aria-pressed', String(item === theme));
      });
      document.documentElement.style.colorScheme = theme.dataset.themeChoice === 'dark' ? 'dark' : 'light';
    }

    const term = event.target.closest('.term-tab');
    if (term) {
      term.closest('.term-tabs')?.querySelectorAll('.term-tab').forEach((item) => {
        item.setAttribute('aria-pressed', String(item === term));
      });
    }

    const option = event.target.closest('.quiz-option');
    if (option) option.setAttribute('aria-pressed', 'true');

    const lessonClose = event.target.closest('.lesson-modal-head button');
    if (lessonClose) {
      requestAnimationFrame(() => returnFocus?.focus());
    }
  });

  window.addEventListener('popstate', () => {
    const view = location.hash.slice(1) || 'home';
    requestAnimationFrame(() => document.querySelector(`#view-${view} h1`)?.focus());
  });

  document.addEventListener('keydown', (event) => {
    const card = event.target.closest('.chapter-card[data-chapter]');
    if (card && (event.key === 'Enter' || event.key === ' ')) {
      event.preventDefault();
      card.click();
    }

    const overlay = document.querySelector('.lesson-overlay');
    if (!overlay) return;
    if (event.key === 'Escape') {
      overlay.remove();
      returnFocus?.focus();
      return;
    }
    if (event.key !== 'Tab') return;

    const focusable = [...overlay.querySelectorAll('button:not(:disabled), a[href], input:not(:disabled), select:not(:disabled), textarea:not(:disabled), [tabindex]:not([tabindex="-1"])')];
    if (!focusable.length) return;
    const first = focusable[0];
    const last = focusable[focusable.length - 1];
    if (!overlay.contains(document.activeElement)) {
      event.preventDefault();
      (event.shiftKey ? last : first).focus();
    } else if (event.shiftKey && document.activeElement === first) {
      event.preventDefault();
      last.focus();
    } else if (!event.shiftKey && document.activeElement === last) {
      event.preventDefault();
      first.focus();
    }
  });

  const observer = new MutationObserver(() => {
    const activeView = document.querySelector('.view.active-view');
    if (activeView) {
      const view = activeView.id.replace('view-', '');
      document.querySelectorAll('.nav-item[data-view]').forEach((item) => {
        item.setAttribute('aria-current', item.dataset.view === view ? 'page' : 'false');
      });
      document.querySelectorAll('.view').forEach((section) => section.toggleAttribute('hidden', section !== activeView));
      document.title = `${viewNames[view] || 'Học Triết'} · Học Triết`;
    }
    document.querySelectorAll('.chapter-card[data-chapter]').forEach((card) => {
      card.setAttribute('role', 'link');
      card.setAttribute('tabindex', '0');
      const name = card.querySelector('h3')?.textContent?.trim();
      if (name) card.setAttribute('aria-label', `Mở chương: ${name}`);
    });
    document.querySelectorAll('.term-tabs').forEach((group) => {
      group.setAttribute('role', 'group');
      group.setAttribute('aria-label', 'Chọn kỳ học');
      group.querySelectorAll('.term-tab').forEach((tab) => {
        tab.setAttribute('aria-pressed', String(tab.classList.contains('selected')));
      });
    });
    document.querySelectorAll('.library-item > button').forEach((button) => {
      button.setAttribute('aria-expanded', String(button.parentElement.classList.contains('expanded')));
    });
    document.querySelectorAll('.theme-choice').forEach((button) => {
      button.setAttribute('aria-pressed', String(button.classList.contains('selected')));
    });
    document.querySelectorAll('.quiz-option').forEach((button) => {
      button.setAttribute('aria-pressed', String(button.classList.contains('selected')));
    });
    document.querySelectorAll('.lesson-check button').forEach((button) => {
      button.setAttribute('aria-pressed', String(button.classList.contains('correct') || button.classList.contains('incorrect')));
    });
    const modal = document.querySelector('.lesson-modal');
    if (modal && !modal.dataset.focusReady) {
      modalWasOpen = true;
      modal.dataset.focusReady = 'true';
      modal.setAttribute('aria-describedby', 'lessonSummary');
      modal.querySelector('.lesson-callout')?.setAttribute('id', 'lessonSummary');
      modal.querySelector('.lesson-modal-head button')?.focus();
    } else if (!modal && modalWasOpen) {
      modalWasOpen = false;
      returnFocus?.focus();
    }
    const theme = document.body.dataset.theme || 'light';
    document.documentElement.style.colorScheme = theme === 'dark' ? 'dark' : 'light';
    const themeColor = document.querySelector('meta[name="theme-color"]');
    if (themeColor) themeColor.content = ({dark:'#1f2421',gray:'#e7e8e5',sepia:'#f2e9da',mint:'#eaf4ef'})[theme] || '#f7f7f4';
  });
  observer.observe(document.body, { childList: true, subtree: true, attributes: true, attributeFilter: ['class'] });

  const syncText = document.getElementById('syncText');
  if (syncText) {
    const updateSaveState = () => {
      syncText.textContent = 'Đã lưu trên thiết bị';
      syncText.parentElement?.setAttribute('aria-label', 'Tiến độ đã lưu trên thiết bị này');
    };
    window.addEventListener('storage', updateSaveState);
  }

  const initialView = location.hash.slice(1) || 'home';
  syncNavigation(viewNames[initialView] ? initialView : 'home');
})();
