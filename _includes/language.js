(() => {
  const root = document.documentElement;
  const toggle = document.querySelector('.language-toggle');
  const englishTitle = document.title;

  function updateLabels() {
    const chinese = root.lang === 'zh-Hans';
    document.title = chinese ? '张立鼎 | 个人主页' : englishTitle;
    toggle.title = chinese ? 'Switch to English' : '切换到中文';
    toggle.setAttribute('aria-label', toggle.title);
    document.querySelectorAll('[data-zh-alt]').forEach(media => {
      const attr = media.matches('video') ? 'aria-label' : 'alt';
      media.dataset.enAlt ||= media.getAttribute(attr);
      media.setAttribute(attr, chinese ? media.dataset.zhAlt : media.dataset.enAlt);
    });
  }

  toggle.addEventListener('click', () => {
    // Match the same heading, paragraph or list item after the text reflows.
    const top = document.querySelector('.masthead').offsetHeight;
    const content = document.querySelector('.page__content');
    const blocks = content?.querySelectorAll(':scope > p, h1, h2, li, .demo-item, .paper-box, .pdf-link');
    const anchor = blocks && window.scrollY > 0 && Array.from(blocks).find(el => {
      // Heading boxes include a spacer for the sticky navigation.
      const label = el.matches('h1') && el.querySelector(root.lang === 'en' ? '.lang-en' : '.lang-zh');
      const y = (label || el).getBoundingClientRect().top;
      return y >= top && y < window.innerHeight;
    });
    const before = anchor && anchor.getBoundingClientRect().top;

    root.classList.add('language-switching');
    root.lang = root.lang === 'en' ? 'zh-Hans' : 'en';
    updateLabels();
    if (anchor) window.scrollBy(0, anchor.getBoundingClientRect().top - before);
    root.classList.remove('language-switching');
    try {
      localStorage.setItem('homepage-language', root.lang);
    } catch { /* The current page still switches when storage is disabled. */ }
  });

  updateLabels();
  toggle.hidden = false;
  // The navigation is interactive before the profile and demos finish parsing.
  document.addEventListener('DOMContentLoaded', updateLabels);
})();
