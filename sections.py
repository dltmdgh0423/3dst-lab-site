from datetime import date
from html import escape
from urllib.parse import quote

from content import ALUMNI, NEWS, PEOPLE_GROUPS, PROFESSOR, PUBLICATIONS, RESEARCH


def intro(title, eyebrow, description):
    return f"""
    <header class="interior-hero">
      <div class="shell">
        <p class="eyebrow">{escape(eyebrow)}</p>
        <h1>{escape(title)}</h1>
        <p class="lede">{escape(description)}</p>
      </div>
    </header>
    """


def body(content):
    return f'<div class="interior-body"><div class="shell">{content}</div></div>'


def anchor_nav(label, anchors):
    links = "".join(
        f'<a href="#{escape(anchor)}">{escape(title)}</a>' for anchor, title in anchors
    )
    return f'<nav class="anchor-nav" aria-label="{escape(label)}">{links}</nav>'


def research_card(area):
    identifier = escape(area["id"])
    title = escape(area["title"])
    topics = "".join(f"<li>{escape(topic)}</li>" for topic in area["topics"])
    return f"""
    <article class="detail-card" id="{identifier}" aria-labelledby="{identifier}-title">
      <div class="detail-art">
        <img src="../assets/{identifier}.webp" alt="" loading="lazy" decoding="async">
      </div>
      <div class="detail-copy">
        <h2 id="{identifier}-title">{title}</h2>
        <p>{escape(area["description"])}</p>
        <ul class="topic-list" aria-label="Research topics">{topics}</ul>
        <a class="text-link" href="{escape(area['source'])}">More on {title}</a>
      </div>
    </article>
    """


def research_page():
    description = (
        "We study how three-dimensional magnetic fields shape plasmas and use that understanding "
        "to design, control, and optimize fusion devices."
    )
    anchors = [(area["id"], area["title"]) for area in RESEARCH]
    cards = "".join(research_card(area) for area in RESEARCH)
    content = f"""
    {anchor_nav('Research areas', anchors)}
    <div class="detail-grid">{cards}</div>
    <p class="interior-note">Research artwork is conceptual.</p>
    """
    return description, intro("Research", "Magnetic confinement fusion", description) + body(content)


def contact_link(email):
    return f'<a class="text-link" href="mailto:{escape(email)}">{escape(email)}</a>'


def people_grid(people, name_level):
    cards = []
    for person in people:
        name = escape(person["name"])
        role = person.get("role")
        interest = person.get("interest")
        photo = quote(person.get("photo") or "placeholder.webp", safe="")
        role_text = f'<p class="person-role">{escape(role)}</p>' if role else ""
        interest_text = f'<p class="person-interest">{escape(interest)}</p>' if interest else ""
        cards.append(f"""
        <li class="person">
          <img class="person-photo" src="../assets/portraits/{photo}" width="540" height="405"
               alt="" loading="lazy" decoding="async">
          <div class="person-copy">
            <h{name_level}>{name}</h{name_level}>
            {role_text}
            {interest_text}
          </div>
        </li>
        """)
    return '<ul class="people-grid">' + "".join(cards) + "</ul>"


def people_page():
    description = "Meet the researchers advancing three-dimensional plasma physics at 3DST."
    anchors = [("members", "Members"), ("alumni", "Alumni")]
    all_people = [person for group in PEOPLE_GROUPS for person in group["people"]] + ALUMNI
    photo_note = (
        '<p class="roster-note">A sample image marks profiles without a photo.</p>'
        if any(not person.get("photo") for person in all_people)
        else ""
    )
    groups = "".join(
        f"""
        <div class="people-group">
          <h3>{escape(group['title'])}</h3>
          {people_grid(group['people'], 4)}
        </div>
        """
        for group in PEOPLE_GROUPS
    )
    content = f"""
    <div class="section-stack">
      <section class="professor-teaser" id="professor" aria-labelledby="professor-title">
        <div>
          <p class="eyebrow">Professor</p>
          <h2 id="professor-title">{escape(PROFESSOR['name'])}</h2>
          <p>{escape(PROFESSOR['affiliation'])}</p>
        </div>
        <a class="text-link" href="../professor/">View professor profile</a>
      </section>
      <section class="page-section" id="members" aria-labelledby="members-title">
        {anchor_nav('Roster sections', anchors)}
        <h2 id="members-title">Members</h2>
        {photo_note}
        {groups}
      </section>
      <section class="page-section" id="alumni" aria-labelledby="alumni-title">
        <h2 id="alumni-title">Alumni</h2>
        {people_grid(ALUMNI, 3)}
      </section>
    </div>
    """
    return description, intro("People", "Laboratory team", description) + body(content)


def professor_page():
    description = f"Professor {PROFESSOR['name']} studies magnetic confinement fusion at Seoul National University."
    education = "".join(
        f'<li><strong>{escape(degree)}</strong><p>{escape(institution)} · {escape(year)}</p></li>'
        for degree, institution, year in PROFESSOR["education"]
    )
    content = f"""
    <nav class="anchor-nav" aria-label="People">
      <a href="../people/#members">Back to the lab roster</a>
    </nav>
    <div class="professor-layout">
      <section class="page-section" aria-labelledby="professor-research">
        <h2 id="professor-research">Research</h2>
        <p class="professor-bio">{escape(PROFESSOR['bio'])}</p>
        <div class="contact-links">
          {contact_link(PROFESSOR['email'])}
          <a class="text-link" href="{escape(PROFESSOR['source'])}">University profile</a>
        </div>
      </section>
      <section class="page-section" aria-labelledby="professor-education">
        <h2 id="professor-education">Education</h2>
        <ul class="professor-education">{education}</ul>
      </section>
    </div>
    """
    return description, intro(PROFESSOR["name"], "Professor", PROFESSOR["affiliation"]) + body(content)


def publication_card(number, publication):
    year = escape(str(publication["year"]))
    journal = escape(publication["journal"])
    return f"""
    <article class="publication-item" id="paper-{number}" data-publication-entry>
      <p class="publication-meta">{year} · {journal}</p>
      <h2><a href="{escape(publication['source'])}">{escape(publication['title'])}</a></h2>
      <p>{escape(publication['authors'])}</p>
    </article>
    """


def publications_page():
    description = "Browse selected papers from the laboratory on plasma physics and fusion research."
    papers = "".join(publication_card(number, paper) for number, paper in enumerate(PUBLICATIONS, start=1))
    count = len(PUBLICATIONS)
    content = f"""
    <form class="publication-search" role="search" aria-label="Search publications" data-publication-form hidden>
      <label for="publication-query">Filter publications</label>
      <div class="search-controls">
        <input type="search" id="publication-query" name="q" placeholder="Title, author, journal, or year"
          aria-controls="publication-results" data-publication-search>
        <button type="button" data-publication-reset>Clear</button>
      </div>
      <p class="publication-count" data-publication-count aria-live="polite">{count} publications</p>
    </form>
    <div class="publication-list" id="publication-results" data-publication-list>{papers}</div>
    <p class="interior-note" data-publication-empty hidden>No publications match your search.</p>
    """
    return description, intro("Publications", "Research output", description) + body(content)


def news_item(item):
    item_date = date.fromisoformat(item["date"])
    summary = item.get("summary")
    summary_text = f"<p>{escape(summary)}</p>" if summary else ""
    return f"""
    <article class="news-item" id="news-{item_date.isoformat()}">
      <time class="news-date" datetime="{item_date.isoformat()}">{item_date:%d %b %Y}</time>
      <div class="news-copy">
        <h2>{escape(item['title'])}</h2>
        {summary_text}
      </div>
    </article>
    """


def news_page():
    description = "Conference news, awards, and milestones from the 3DST laboratory."
    items = "".join(news_item(item) for item in NEWS)
    content = f"""
    <div class="news-list">{items}</div>
    <p class="interior-note"><a class="text-link" href="https://3dst.snu.ac.kr/news/">SNU news archive</a></p>
    """
    return description, intro("News", "Lab updates", description) + body(content)


def contact_page():
    description = "Get in touch or find the lab on Seoul National University's Gwanak campus."
    map_url = "https://www.google.com/maps/search/?api=1&amp;query=Seoul+National+University+Building+36"
    content = f"""
    <div class="contact-grid">
      <section class="contact-card" aria-labelledby="visit-title">
        <h2 id="visit-title">Visit the lab</h2>
        <address>
          Department of Nuclear Engineering<br>
          Seoul National University<br>
          Building 36, Rooms 205 and 201<br>
          1 Gwanak-ro, Gwanak-gu, Seoul, South Korea
        </address>
        <div class="contact-links">
          <a class="text-link" href="{map_url}">View campus map</a>
          <a class="text-link" href="https://3dst.snu.ac.kr/location/">SNU location page</a>
        </div>
      </section>
      <section class="contact-card" aria-labelledby="email-title">
        <h2 id="email-title">Write to us</h2>
        <dl>
          <dt>Professor {escape(PROFESSOR['name'])}</dt>
          <dd>{contact_link(PROFESSOR['email'])}</dd>
          <dt>Lab representative</dt>
          <dd>{contact_link('peppertonic18@snu.ac.kr')}</dd>
        </dl>
      </section>
    </div>
    """
    return description, intro("Contact", "Seoul National University", description) + body(content)


SECTIONS = [
    ("research", "Research", *research_page()),
    ("people", "People", *people_page()),
    ("professor", "Professor Jong-Kyu Park", *professor_page()),
    ("publications", "Publications", *publications_page()),
    ("news", "News", *news_page()),
    ("contact", "Contact", *contact_page()),
]
