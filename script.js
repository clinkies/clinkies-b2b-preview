// Navigation enhances native, keyboard-accessible links and disclosure elements.
document.documentElement.classList.add('js');
const toggle = document.querySelector('.brand-menu-toggle');
const nav = document.querySelector('.brand-nav');
function closeMenu() { toggle?.setAttribute('aria-expanded', 'false'); nav?.classList.remove('is-open'); }
toggle?.addEventListener('click', () => {
  const open = toggle.getAttribute('aria-expanded') !== 'true';
  toggle.setAttribute('aria-expanded', String(open));
  nav.classList.toggle('is-open', open);
});
document.addEventListener('click', event => {
  document.querySelectorAll('.nav-group[open]').forEach(group => {
    if (!group.contains(event.target)) group.removeAttribute('open');
  });
  if (!event.target.closest('.brand-header')) closeMenu();
});
document.addEventListener('keydown', event => {
  if (event.key === 'Escape') {
    const menuWasOpen = toggle?.getAttribute('aria-expanded') === 'true';
    document.querySelectorAll('.nav-group[open]').forEach(group => {
      if (group.contains(document.activeElement)) group.querySelector('summary')?.focus();
      group.removeAttribute('open');
    });
    closeMenu();
    if (menuWasOpen) toggle?.focus();
  }
});
nav?.addEventListener('click', event => { if (event.target.closest('a')) closeMenu(); });
