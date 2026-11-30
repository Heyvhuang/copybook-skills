for (const fig of document.querySelectorAll('figure.film')) {
  const video = fig.querySelector('video');
  const poster = fig.querySelector('img');
  const button = fig.querySelector('.film-play');
  const loops = fig.dataset.loop === 'true';
  const still = matchMedia('(prefers-reduced-motion: reduce)').matches || navigator.connection?.saveData === true;
  let held = false;
  let seen = false;

  const label = () => { button.textContent = video.paused ? 'Play' : 'Pause'; };
  const reveal = () => {
    if (!poster) return;
    const show = () => { poster.style.opacity = '0'; video.style.opacity = '1'; };
    if ('requestVideoFrameCallback' in video) video.requestVideoFrameCallback(show);
    else video.addEventListener('timeupdate', show, { once: true });
  };
  const play = () => {
    if (video.ended) video.currentTime = 0;
    video.loop = loops && !still;
    video.play().then(reveal, () => { held = true; }).finally(label);
  };

  if (poster) video.style.opacity = '0';
  video.controls = false;
  video.tabIndex = -1;
  button.hidden = false;
  video.addEventListener('pause', label);
  video.addEventListener('play', label);
  button.addEventListener('click', () => {
    if (video.paused) { held = false; play(); } else { held = true; video.pause(); }
  });

  if (still || !loops) { label(); continue; }
  new IntersectionObserver(([entry]) => {
    seen = entry.isIntersecting;
    if (seen && !held) play();
    if (!seen) video.pause();
  }, { threshold: 0.35 }).observe(fig);
  document.addEventListener('visibilitychange', () => {
    if (document.hidden) video.pause();
    else if (seen && !held) play();
  });
}
