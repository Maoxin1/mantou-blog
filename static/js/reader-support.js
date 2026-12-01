for (const block of document.querySelectorAll('[data-support-crypto]')) {
  const button = block.querySelector('[data-support-copy]');
  const address = block.querySelector('[data-support-address]');
  const status = block.querySelector('[data-support-status]');
  if (!button || !address) continue;
  button.addEventListener('click', async () => {
    const value = (address.textContent || '').trim();
    if (!value) return;
    try {
      await navigator.clipboard.writeText(value);
      const doneLabel = button.dataset.copyDone || 'Copied';
      button.textContent = doneLabel;
      if (status) status.textContent = doneLabel;
      setTimeout(() => {
        button.textContent = button.dataset.copyDefault || 'Copy';
        if (status) status.textContent = '';
      }, 2000);
    } catch {
      const selection = window.getSelection();
      if (selection) {
        const range = document.createRange();
        range.selectNodeContents(address);
        selection.removeAllRanges();
        selection.addRange(range);
      }
    }
  });
}
