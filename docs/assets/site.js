const menu = document.querySelector(".menu-toggle");
const nav = document.querySelector("#main-nav");

if (menu && nav) {
  const mobile = window.matchMedia("(max-width: 760px)");

  function setMenu(open) {
    menu.setAttribute("aria-expanded", String(open));
    nav.hidden = mobile.matches && !open;
  }

  function syncMenu() {
    menu.hidden = !mobile.matches;
    setMenu(false);
  }

  menu.addEventListener("click", () => {
    setMenu(menu.getAttribute("aria-expanded") === "false");
  });

  nav.addEventListener("click", (event) => {
    if (event.target.closest("a") && mobile.matches) {
      setMenu(false);
    }
  });

  document.addEventListener("keydown", (event) => {
    if (event.key === "Escape" && menu.getAttribute("aria-expanded") === "true") {
      setMenu(false);
      menu.focus();
    }
  });

  mobile.addEventListener("change", syncMenu);
  syncMenu();
}

const heroVideo = document.querySelector(".hero-video");

if (heroVideo) {
  const reducedMotion = window.matchMedia("(prefers-reduced-motion: reduce)");

  if (!reducedMotion.matches && !navigator.connection?.saveData) {
    heroVideo.play().catch(() => {
      // Native playback controls are available when autoplay is blocked.
    });
  }

  reducedMotion.addEventListener("change", (event) => {
    if (event.matches) {
      heroVideo.pause();
    }
  });
}

const search = document.querySelector("[data-publication-search]");
const publicationForm = document.querySelector("[data-publication-form]");

if (search && publicationForm) {
  const reset = publicationForm.querySelector("[data-publication-reset]");
  const entries = [...document.querySelectorAll("[data-publication-entry]")];
  const count = document.querySelector("[data-publication-count]");
  const empty = document.querySelector("[data-publication-empty]");

  function normalized(value) {
    return value.normalize("NFKD").toLowerCase().replace(/[\u0300-\u036f]/g, "");
  }

  const indexed = entries.map((entry) => ({
    entry,
    text: normalized(entry.textContent),
  }));

  function filterPublications() {
    const terms = normalized(search.value).trim().split(/\s+/).filter(Boolean);
    let visible = 0;

    for (const { entry, text } of indexed) {
      const matches = terms.every((term) => text.includes(term));
      entry.hidden = !matches;
      visible += Number(matches);
    }

    count.textContent = `${visible} ${visible === 1 ? "publication" : "publications"}`;
    empty.hidden = visible !== 0;
    reset.disabled = search.value.length === 0;
  }

  publicationForm.addEventListener("submit", (event) => event.preventDefault());
  search.addEventListener("input", filterPublications);
  reset.addEventListener("click", () => {
    search.value = "";
    filterPublications();
    search.focus();
  });
  publicationForm.hidden = false;
  filterPublications();
}
