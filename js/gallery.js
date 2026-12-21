(() => {
  const cards = [...document.querySelectorAll('.gallery-card')];
  const filters = [...document.querySelectorAll('[data-filter]')];
  const dialog = document.querySelector('.gallery-dialog');
  if (!dialog) return;
  const image = dialog.querySelector('img');
  const caption = dialog.querySelector('[data-caption]');
  let selected = 0;
  let opener = null;
  const visible = () => cards.filter(card => !card.hidden);
  filters.forEach(button => button.addEventListener('click', () => {
    filters.forEach(item => item.setAttribute('aria-pressed', String(item === button)));
    cards.forEach(card => {
      card.hidden = button.dataset.filter !== 'All photos' && card.dataset.category !== button.dataset.filter;
    });
  }));
  if (typeof dialog.showModal !== 'function') return;
  function show(index) {
    const list = visible();
    selected = (index + list.length) % list.length;
    const card = list[selected];
    image.src = card.href;
    image.alt = card.querySelector('img').alt;
    caption.textContent = image.alt + ' · ' + (selected + 1) + ' / ' + list.length;
  }
  cards.forEach(card => card.addEventListener('click', event => {
    if (event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) return;
    event.preventDefault();
    opener = card;
    show(visible().indexOf(card));
    dialog.showModal();
  }));
  dialog.querySelector('[data-prev]').addEventListener('click', () => show(selected - 1));
  dialog.querySelector('[data-next]').addEventListener('click', () => show(selected + 1));
  dialog.querySelector('[data-close]').addEventListener('click', () => dialog.close());
  dialog.addEventListener('keydown', event => {
    if (event.key === 'ArrowLeft' || event.key === 'ArrowRight') {
      event.preventDefault();
      show(selected + (event.key === 'ArrowLeft' ? -1 : 1));
    }
  });
  dialog.addEventListener('close', () => {
    if (opener) opener.focus();
    image.removeAttribute('src');
  });
})();
