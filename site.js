(() => {
  const header = document.querySelector('.site-header');
  const button = document.querySelector('.menu-toggle');
  const navigation = document.querySelector('#navigation');
  const compact = window.matchMedia('(max-width: 56rem)');

  function setMenu(open) {
    button.setAttribute('aria-expanded', String(open));
    navigation.hidden = compact.matches && !open;
    header.classList.toggle('menu-open', compact.matches && open);
  }

  if (header && button && navigation) {
    button.hidden = false;
    setMenu(false);
    button.addEventListener('click', () => setMenu(button.getAttribute('aria-expanded') !== 'true'));
    navigation.addEventListener('click', (event) => {
      const link = event.target.closest('a[href^="#"]');
      if (!link || !compact.matches) return;
      setMenu(false);
      const target = document.getElementById(link.hash.slice(1));
      if (target) {
        target.tabIndex = -1;
        target.focus({ preventScroll: true });
      }
    });
    document.addEventListener('keydown', (event) => {
      if (event.key === 'Escape' && compact.matches && button.getAttribute('aria-expanded') === 'true') {
        setMenu(false);
        button.focus();
      }
    });
    compact.addEventListener('change', () => setMenu(false));
  }

  const languageToggle = document.querySelector('.language-toggle');
  if (languageToggle) {
    const vietnamese = {};
    document.querySelectorAll('[data-i18n]').forEach((node) => { vietnamese[node.dataset.i18n] = node.textContent; });
    document.querySelectorAll('[data-i18n-aria]').forEach((node) => { vietnamese[node.dataset.i18nAria] = node.getAttribute('aria-label'); });
    document.querySelectorAll('[data-i18n-alt]').forEach((node) => { vietnamese[node.dataset.i18nAlt] = node.getAttribute('alt'); });
    const english = {
      skip: 'Skip to main content', menu: 'Menu', navLabel: 'Main navigation',
      brandLabel: 'Phía Sau Màn Nhung, back to top', navStory: 'Our story', navPeople: 'People',
      navVision: 'Vision', navContact: 'Contact', heroEyebrow: 'Stories from behind the scenes',
      heroLead: 'Behind every moment in the spotlight are people who deserve to be seen.',
      explore: 'Discover the story', storyTitle: 'When the audience sees the light.',
      storyLead: 'A song has just ended. The lights are still warm. In the wings, someone is already preparing for the next moment.',
      storyBody: 'One person makes a plan. Another keeps the show on time. Someone stays to gather the cables. Phía Sau Màn Nhung makes space for work that often goes unseen.',
      status: 'This website is being updated.', peopleTitle1: 'The people', peopleTitle2: 'behind it all.',
      peopleLead: 'There are many ways to help create a moment in the spotlight.',
      role1: 'The creators', role1Body: 'Producers, writers, directors, choreographers and designers turn an idea into a work of art.',
      role2: 'The crew', role2Body: 'Sound, lighting, stage and logistics teams and coordinators bring every cue together.',
      role3: 'The supporters', role3Body: 'Managers, mentors, teachers, family and others offer opportunities, listen and stand alongside artists.',
      role4: 'The connectors', role4Body: 'Communicators, partners, sponsors and communities help bring a work to its audience.',
      imageAlt: 'An illustration of a backstage worktable beside a stage light and velvet curtain.',
      imageCaption: 'Illustration of a backstage space', visionTitle1: 'A fuller picture of', visionTitle2: 'the spotlight.',
      visionBody: 'The project aims to recognize backstage contributions using verified information. Each person has the right to decide which stories and images are shared.',
      relatedEyebrow: 'Related website', relatedBody: 'From the people behind the scenes, the story continues with those who step into the light.',
      relatedLink: 'Discover Đường Sao Tỏa Sáng', externalNote: 'This link opens the duongsaotoasang.com homepage in a new tab.',
      contactTitle1: 'Connect', contactTitle2: 'with us.', contactBody: 'The project welcomes ideas from artists, backstage teams, partners and people who care about the craft.',
      backTop: 'Back to top ↑'
    };
    let language = 'vi';
    languageToggle.hidden = false;
    languageToggle.addEventListener('click', () => {
      language = language === 'vi' ? 'en' : 'vi';
      const copy = language === 'en' ? english : vietnamese;
      document.documentElement.lang = language;
      document.querySelectorAll('[data-i18n]').forEach((node) => { node.textContent = copy[node.dataset.i18n]; });
      document.querySelectorAll('[data-i18n-aria]').forEach((node) => { node.setAttribute('aria-label', copy[node.dataset.i18nAria]); });
      document.querySelectorAll('[data-i18n-alt]').forEach((node) => { node.setAttribute('alt', copy[node.dataset.i18nAlt]); });
      languageToggle.textContent = language === 'vi' ? 'EN' : 'VI';
      languageToggle.setAttribute('aria-label', language === 'vi' ? 'Switch to English' : 'Chuyển sang tiếng Việt');
      document.title = language === 'vi' ? 'Phía Sau Màn Nhung | Những người đứng sau ánh hào quang' : 'Phía Sau Màn Nhung | The people behind the spotlight';
    });
  }

  const roles = [...document.querySelectorAll('.role')];
  roles.forEach((role) => role.addEventListener('toggle', () => {
    if (!role.open) return;
    roles.forEach((other) => { if (other !== role) other.open = false; });
  }));

  if ('IntersectionObserver' in window && !window.matchMedia('(prefers-reduced-motion: reduce)').matches) {
    const sections = document.querySelectorAll('[data-reveal]');
    const observer = new IntersectionObserver((entries) => {
      entries.forEach((entry) => {
        if (!entry.isIntersecting) return;
        entry.target.classList.add('is-visible');
        observer.unobserve(entry.target);
      });
    }, { threshold: .08, rootMargin: '0px 0px 0px 0px' });
    document.documentElement.classList.add('js-reveal');
    sections.forEach((section) => observer.observe(section));
  }
})();
