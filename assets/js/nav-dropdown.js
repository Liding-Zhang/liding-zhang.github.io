document.querySelectorAll('.masthead__tools .nav-dropdown').forEach(function (menu) {
  const trigger = menu.querySelector('summary');
  let hoverOnly = false;

  function close() {
    menu.open = false;
    hoverOnly = false;
  }

  menu.addEventListener('pointerenter', function (event) {
    if (event.pointerType === 'mouse' && !menu.open) {
      menu.open = true;
      hoverOnly = true;
    }
  });

  menu.addEventListener('pointerleave', function () {
    if (hoverOnly && !menu.contains(document.activeElement)) close();
  });

  trigger.addEventListener('click', function (event) {
    // The first click keeps a hovered menu open. Further clicks toggle it natively.
    if (hoverOnly) {
      event.preventDefault();
      hoverOnly = false;
    }
  });

  document.addEventListener('click', function (event) {
    if (!menu.contains(event.target) || event.target.closest('a')) close();
  });

  menu.addEventListener('focusout', function (event) {
    if (!menu.contains(event.relatedTarget)) close();
  });

  document.addEventListener('keydown', function (event) {
    if (menu.open && event.key === 'Escape') {
      if (menu.contains(document.activeElement)) trigger.focus();
      close();
    }
  });
});

// Keep the current section in sync with scrolling, deep links and language changes.
(() => {
  const header = document.querySelector('.masthead');
  const links = header.querySelectorAll('.masthead__home, .masthead__links a');
  const sections = Array.from(links, link => ({
    link, section: document.getElementById(link.hash.slice(1))
  })).filter(item => item.section);
  if (!sections.length) return;

  let current = header.querySelector('[aria-current]');
  let pending = false;

  function update() {
    pending = false;
    const edge = header.getBoundingClientRect().bottom;
    const atEnd = window.scrollY + window.innerHeight >= document.documentElement.scrollHeight - 1;
    let active = sections[0].link;
    for (const {link, section} of sections) {
      if (atEnd || section.getBoundingClientRect().top <= edge) active = link;
    }
    if (active === current) return;
    current?.removeAttribute('aria-current');
    active.setAttribute('aria-current', 'location');
    current = active;
  }

  function schedule() {
    if (pending) return;
    pending = true;
    requestAnimationFrame(update);
  }

  window.addEventListener('scroll', schedule, { passive: true });
  window.addEventListener('resize', schedule);
  new MutationObserver(schedule).observe(document.documentElement, { attributeFilter: ['lang'] });
  if ('ResizeObserver' in window) new ResizeObserver(schedule).observe(document.body);
  update();
})();
