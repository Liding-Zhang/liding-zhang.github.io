(() => {
  const demos = document.querySelectorAll('.project-demo');
  const manual = window.matchMedia('(prefers-reduced-motion: reduce)').matches ||
    navigator.connection?.saveData;

  function show(video) {
    if (!video.src) video.src = video.dataset.src;
    if (manual) {
      video.controls = true;
      return;
    }
    video.play().catch(error => {
      // A quick scroll can interrupt play() before the first frame.
      if (error.name === 'NotAllowedError') video.controls = true;
    });
  }

  if (!('IntersectionObserver' in window)) {
    demos.forEach(show);
    return;
  }

  const observer = new IntersectionObserver(entries => {
    entries.forEach(({target, isIntersecting}) => {
      if (isIntersecting) show(target);
      else target.pause();
    });
  });
  demos.forEach(video => observer.observe(video));
})();
