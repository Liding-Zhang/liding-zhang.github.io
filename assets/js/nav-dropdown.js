document.querySelectorAll('#site-nav .nav-dropdown').forEach(function (menu) {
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
