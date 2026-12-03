from html import escape
from pathlib import Path

from content import NEWS, PUBLICATIONS, RESEARCH
from sections import SECTIONS


ROOT = Path(__file__).resolve().parent
DOCS = ROOT / "docs"
NAVIGATION = (
    ("research", "Research"),
    ("people", "People"),
    ("publications", "Publications"),
    ("news", "News"),
    ("contact", "Contact"),
)
LAB = "3-Dimensional Stellarator & Tokamak Laboratory"


def header(prefix, page):
    links = []
    for slug, label in NAVIGATION:
        current = ' aria-current="page"' if page == slug else ""
        if page == "professor" and slug == "people":
            current = ' aria-current="location"'
        style = ' class="nav-contact"' if slug == "contact" else ""
        links.append(f'<a href="{prefix}{slug}/"{style}{current}>{label}</a>')

    return f"""
    <a class="skip-link" href="#main-content">Skip to content</a>
    <header class="site-header">
      <div class="shell header-row">
        <a class="brand" href="{prefix}" aria-label="3DST Laboratory home">
          <span class="brand-word">3DST<span>.</span></span>
          <span class="brand-caption">Stellarator &amp; Tokamak<br>Laboratory</span>
        </a>
        <button class="menu-toggle" type="button" aria-expanded="false" aria-controls="main-nav" hidden>
          Menu <span class="menu-icon" aria-hidden="true"></span>
        </button>
        <nav class="main-nav" id="main-nav" aria-label="Main navigation">
          {"".join(links)}
        </nav>
      </div>
    </header>"""


def footer(prefix):
    return f"""
    <footer class="site-footer">
      <div class="shell footer-inner">
        <div>
          <a class="brand footer-brand" href="{prefix}" aria-label="3DST Laboratory home">
            <span class="brand-word">3DST<span>.</span></span>
          </a>
          <p>3-Dimensional Stellarator &amp; Tokamak Laboratory<br>
          Department of Nuclear Engineering, Seoul National University</p>
        </div>
        <div class="footer-links">
          <a href="{prefix}contact/">Contact the lab</a>
          <a href="https://3dst.snu.ac.kr/">SNU lab website</a>
        </div>
      </div>
    </footer>"""


def layout(title, description, body, page):
    prefix = "../" if page else "./"
    full_title = f"{title} | 3DST Laboratory" if page else f"3DST Laboratory | {LAB}"
    return f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="description" content="{escape(description)}">
  <meta name="theme-color" content="#09101a">
  <title>{escape(full_title)}</title>
  <link rel="icon" href="{prefix}assets/favicon.png" type="image/png">
  <link rel="stylesheet" href="{prefix}assets/site.css">
  <script src="{prefix}assets/site.js" defer></script>
</head>
<body>
  {header(prefix, page)}
  <main id="main-content" tabindex="-1">
    {body}
  </main>
  {footer(prefix)}
</body>
</html>
"""


def research_tile(item):
    slug = escape(item["id"])
    return f"""
    <article class="research-tile">
      <a href="./research/#{slug}">
        <div class="tile-image">
          <img src="./assets/{slug}.webp" alt="" width="920" height="520" loading="lazy">
        </div>
        <div class="tile-copy">
          <h3>{escape(item["title"])}</h3>
          <span class="tile-arrow" aria-hidden="true">↗</span>
        </div>
      </a>
      <p>{escape(item["summary"])}</p>
    </article>"""


def home():
    news = "".join(
        f'<li><time datetime="{escape(item["date"])}">{escape(item["date"].replace("-", "."))}</time>'
        f'<a href="./news/#news-{escape(item["date"])}">{escape(item["title"])}</a></li>'
        for item in NEWS[:2]
    )
    publications = "".join(
        f'<li><span>{escape(str(item["year"]))} · {escape(item["journal"])}</span>'
        f'<a href="./publications/#paper-{number}">{escape(item["title"])}</a></li>'
        for number, item in enumerate(PUBLICATIONS[:2], start=1)
    )
    return f"""
    <section class="hero" aria-labelledby="home-title">
      <div class="shell hero-inner">
        <div class="hero-copy">
          <p class="eyebrow hero-kicker">Seoul National University</p>
          <h1 id="home-title">Fusion takes<br>shape in <em>3D.</em></h1>
          <p class="hero-description">We study how three-dimensional magnetic fields shape plasmas and use that understanding to design better stellarators and tokamaks.</p>
          <a class="primary-button" href="./research/">Explore our research</a>
        </div>
        <figure class="hero-figure">
          <video class="hero-video" width="960" height="540" controls loop muted playsinline preload="none"
                 poster="./assets/lab-hero-poster.webp" aria-labelledby="hero-video-caption">
            <source src="./assets/lab-hero.mp4" type="video/mp4">
          </video>
          <figcaption>
            <span id="hero-video-caption">Stellarator cutaway animation</span>
            <a href="./assets/lab-hero.mp4">Open video</a>
          </figcaption>
        </figure>
      </div>
    </section>

    <section class="home-research" aria-labelledby="research-overview-title">
      <div class="shell">
        <div class="section-heading">
          <h2 id="research-overview-title">Research</h2>
          <p>From magnetic geometry to fusion reactor design.</p>
        </div>
        <div class="research-grid">{"".join(research_tile(item) for item in RESEARCH)}</div>
      </div>
    </section>

    <section class="home-about" aria-labelledby="about-title">
      <div class="shell about-grid">
        <h2 id="about-title">About the lab</h2>
        <div>
          <p>At the 3DST Laboratory, we develop theoretical and computational models of magnetically confined plasmas. We connect equilibrium, stability, and transport across physical scales, and test those predictions with domestic and international collaborators.</p>
          <a class="text-link" href="./people/">Meet the team</a>
        </div>
      </div>
    </section>

    <section class="home-updates" aria-label="News and publications">
      <div class="shell updates-grid">
        <section aria-labelledby="home-publications">
          <div class="updates-heading">
            <h2 id="home-publications">Publications</h2>
            <a class="text-link" href="./publications/">Browse papers</a>
          </div>
          <ul class="updates-list">{publications}</ul>
        </section>
        <section aria-labelledby="home-news">
          <div class="updates-heading">
            <h2 id="home-news">News</h2>
            <a class="text-link" href="./news/">All news</a>
          </div>
          <ul class="updates-list">{news}</ul>
        </section>
      </div>
    </section>"""


def write_page(destination, html):
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(html, encoding="utf-8")


def main():
    write_page(
        DOCS / "index.html",
        layout(
            "Home",
            "The 3DST Laboratory at Seoul National University studies three-dimensional "
            "magnetic fields, plasma physics, and fusion reactor design.",
            home(),
            "",
        ),
    )
    for slug, title, description, body in SECTIONS:
        write_page(DOCS / slug / "index.html", layout(title, description, body, slug))
    (DOCS / ".nojekyll").touch()


if __name__ == "__main__":
    main()
