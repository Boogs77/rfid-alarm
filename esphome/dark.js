// Always use the dark theme: press the page's own theme switch once if it starts light.
(function () {
  let tries = 0;
  const darken = setInterval(() => {
    const app = document.querySelector('esp-app');
    const toggle = app && app.shadowRoot && app.shadowRoot.querySelector('#scheme');
    const scheme = document.documentElement.style.colorScheme;
    if (toggle && scheme) {
      if (scheme === 'light') toggle.click();
      clearInterval(darken);
    } else if (++tries > 100) {
      clearInterval(darken);
    }
  }, 200);
})();
