'use strict';

// Change this URL once when the permanent wholesale enquiry page is live.
const SITE_CONFIG = Object.freeze({
  quoteUrl: 'https://clinkies.com/quote-custom-business-stubby-holders/'
});

document.querySelectorAll('[data-quote]').forEach((link) => {
  link.href = SITE_CONFIG.quoteUrl;
});

const menuToggle = document.querySelector('.menu-toggle');
const navigation = document.querySelector('#primary-navigation');
if (menuToggle && navigation) {
  document.documentElement.classList.add('js');
  menuToggle.hidden = false;
  const closeMenu = () => {
    menuToggle.setAttribute('aria-expanded', 'false');
    navigation.classList.remove('is-open');
  };
  menuToggle.addEventListener('click', () => {
    const expanded = menuToggle.getAttribute('aria-expanded') !== 'true';
    menuToggle.setAttribute('aria-expanded', String(expanded));
    navigation.classList.toggle('is-open', expanded);
  });
  navigation.querySelectorAll('a').forEach((link) => link.addEventListener('click', closeMenu));
  document.addEventListener('keydown', (event) => {
    if (event.key === 'Escape' && menuToggle.getAttribute('aria-expanded') === 'true') {
      closeMenu();
      menuToggle.focus();
    }
  });
  document.addEventListener('click', (event) => {
    if (!event.target.closest('.header-inner')) closeMenu();
  });
  window.matchMedia('(min-width: 1001px)').addEventListener('change', closeMenu);
}

document.querySelector('#year').textContent = String(new Date().getFullYear());
