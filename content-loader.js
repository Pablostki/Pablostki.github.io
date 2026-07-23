/*
  Carga el texto del sitio desde /content/<page>.json.
  Cada elemento con [data-key] se rellena según ese archivo:
  - texto simple  -> innerHTML del elemento
  - array simple  -> si el elemento es <ul>, arma <li>; si tiene la clase
                     "project-tags" o "tag-list", arma <span class="tag">
  - "about.skills" y "contact.links" tienen manejo especial (ver abajo)

  Para editar los textos del sitio, abre el archivo content/<page>.json
  correspondiente (el mismo nombre que data-content en <body>) y guarda.
  No hace falta tocar el HTML.
*/
(function () {
  function getByPath(obj, path) {
    return path.split('.').reduce((o, k) => (o == null ? undefined : o[k]), obj);
  }

  function renderTags(container, items) {
    container.innerHTML = items.map((t) => `<span class="tag">${t}</span>`).join('');
  }

  function renderList(container, items) {
    container.innerHTML = items.map((t) => `<li>${t}</li>`).join('');
  }

  function renderSkills(container, skills) {
    container.innerHTML = skills
      .map(
        (s) => `
        <div class="skill">
          <span class="skill-name">${s.name}</span>
          <div class="skill-bar-track"><div class="skill-bar-fill" style="width:${s.level}%"></div></div>
        </div>`
      )
      .join('');
  }

  function renderContactLinks(container, links) {
    container.innerHTML = links
      .map(
        (l) => `
        <li>
          <a href="${l.href}"${l.href.startsWith('http') ? ' target="_blank" rel="noopener"' : ''}>
            <span class="link-label">${l.label}</span>
            <span class="link-arrow">→</span>
          </a>
        </li>`
      )
      .join('');
  }

  async function init() {
    const page = document.body.dataset.content;
    if (!page) return;

    let data;
    try {
      const res = await fetch(`content/${page}.json`);
      data = await res.json();
    } catch (err) {
      console.error(`No se pudo cargar content/${page}.json`, err);
      return;
    }

    if (data.page_title) document.title = data.page_title;

    document.querySelectorAll('[data-key]').forEach((el) => {
      const key = el.dataset.key;
      const value = getByPath(data, key);
      if (value === undefined) return;

      if (key === 'about.skills') {
        renderSkills(el, value);
      } else if (key === 'contact.links') {
        renderContactLinks(el, value);
      } else if (Array.isArray(value)) {
        if (el.tagName === 'UL' || el.tagName === 'OL') {
          renderList(el, value);
        } else {
          renderTags(el, value);
        }
      } else {
        el.innerHTML = value;
      }
    });
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', init);
  } else {
    init();
  }
})();
