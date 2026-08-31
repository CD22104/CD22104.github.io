(() => {
  const menuButton = document.querySelector('.menu-toggle');
  const navigation = document.querySelector('.site-nav');
  const navigationLinks = [...document.querySelectorAll('.site-nav a')];
  const sectionLinks = navigationLinks.filter((link) => link.getAttribute('href')?.startsWith('#'));
  const sections = sectionLinks
    .map((link) => document.querySelector(link.getAttribute('href')))
    .filter(Boolean);

  const closeMenu = () => {
    navigation.classList.remove('open');
    menuButton.setAttribute('aria-expanded', 'false');
    document.body.classList.remove('menu-open');
  };

  menuButton.addEventListener('click', () => {
    const willOpen = !navigation.classList.contains('open');
    navigation.classList.toggle('open', willOpen);
    menuButton.setAttribute('aria-expanded', String(willOpen));
    document.body.classList.toggle('menu-open', willOpen);
  });

  navigationLinks.forEach((link) => link.addEventListener('click', closeMenu));

  document.addEventListener('keydown', (event) => {
    if (event.key === 'Escape' && navigation.classList.contains('open')) {
      closeMenu();
      menuButton.focus();
    }
  });

  const updateCurrentSection = () => {
    const marker = window.scrollY + 140;
    let currentId = '';
    sections.forEach((section) => {
      if (section.offsetTop <= marker) currentId = section.id;
    });
    sectionLinks.forEach((link) => {
      const isCurrent = link.getAttribute('href') === `#${currentId}`;
      if (isCurrent) link.setAttribute('aria-current', 'true');
      else link.removeAttribute('aria-current');
    });
  };

  let ticking = false;
  window.addEventListener('scroll', () => {
    if (!ticking) {
      window.requestAnimationFrame(() => {
        updateCurrentSection();
        ticking = false;
      });
      ticking = true;
    }
  }, { passive: true });

  window.addEventListener('resize', () => {
    if (window.innerWidth > 900) closeMenu();
  });

  updateCurrentSection();
})();
