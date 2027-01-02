"""Fail a release on broken article links, missing translations or incomplete catalogues."""
from html.parser import HTMLParser
import json
from pathlib import Path
from urllib.parse import unquote, urljoin, urlsplit
from xml.etree import ElementTree as ET

PREFIX = "/ISEFRobot/"
ANALYSIS_STEPS = ("problem", "importance", "gap", "idea", "implementation", "experiment", "takeaway")


class Page(HTMLParser):
    def __init__(self, content):
        super().__init__()
        self.ids, self.links = set(), []
        self.locale = self.other = self.canonical = ""
        self.duplicates = set()
        self.figures = []
        self.feed(content)

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if "id" in a:
            if a["id"] in self.ids:
                self.duplicates.add(a["id"])
            self.ids.add(a["id"])
        if tag == "img" and "data-original" in a:
            self.figures.append((a["src"], a.get("alt", "")))
        if tag == "html":
            self.locale = a.get("lang", "")
        if tag == "link" and a.get("rel") == "canonical":
            self.canonical = a["href"]
        if tag == "a" and "ir-lang" in a.get("class", "").split():
            self.other = a["href"]
        if tag in ("a", "link", "script", "img", "source"):
            ref = a.get("href", a.get("src"))
            if ref:
                self.links.append(ref)


def verify(site: Path, projects, library):
    pages = {
        file.relative_to(site).as_posix().removesuffix("index.html"):
        Page(file.read_text(encoding="utf-8"))
        for file in site.rglob("index.html")
    }
    assert len(pages) >= 2 and "" in pages
    errors = []
    downloads = {p.name for p in (site / "downloads").iterdir() if p.is_file()}
    for name in sorted(downloads):
        if name.endswith(".pdf"):
            title, _, lang = name[:-4].rpartition("-")
            if not title or lang not in ("zh", "en"):
                errors.append(f"Expected a language suffix for {name}")
                continue
            for locale in ("zh", "en"):
                if f"{title}-{locale}.pdf" not in downloads:
                    errors.append(f"Missing {locale} edition of {title}")
        for index in ("resources/", "en/resources/"):
            if index not in pages or f"{PREFIX}downloads/{name}" not in pages[index].links:
                errors.append(f"{index} missing link to {name}")
    links = 0
    pairs = {}
    for xml in (site / "sitemap.xml", site / "en" / "sitemap.xml"):
        index = json.loads((xml.parent / 'search.json').read_text('utf-8'))
        locations = {item['location'] for item in index['items']}
        assert all(f"projects/{p['slug']}/" in locations for p in library.values())
        prefix = "en/" if xml.parent.name == "en" else ""
        directory = pages[prefix + "analysis/"]
        home = pages[prefix]
        if not any(urljoin(home.canonical, ref) == directory.canonical for ref in home.links):
            errors.append(f"{prefix} missing analysis index link")
        for record in (p for p in projects if p.get("analysis")):
            route = f"analysis/{record['slug']}/"
            article = pages.get(prefix + route)
            if not article:
                errors.append(f"{prefix}{route} missing analysis")
                continue
            if not all(step in article.ids and f"{route}#{step}" in locations
                       for step in ANALYSIS_STEPS):
                errors.append(f"{prefix}{route} missing section or search entry")
            if not any(link.endswith(f"projectId={record['id']}") for link in article.links):
                errors.append(f"{prefix}{route} missing original abstract")
            for link in record.get("links", []):
                source = link.get("key") or link.get("quick")
                if source and link["url"] not in article.links:
                    errors.append(f"{prefix}{route} missing source {source}")
            targets = {urljoin(directory.canonical, ref) for ref in directory.links}
            if not all(f"{article.canonical}#{step}" in targets for step in ANALYSIS_STEPS):
                errors.append(f"{prefix} missing question links to {route}")
            figure_dir = site / "assets" / record["code"].lower()
            if figure_dir.is_dir():
                expected = {PREFIX + file.relative_to(site).as_posix()
                            for file in figure_dir.iterdir() if file.suffix in {".jpg", ".png"}}
                if {src for src, _ in article.figures} != expected or any(not alt for _, alt in article.figures):
                    errors.append(f"{prefix}{route} missing original figure or description")
            story = pages[f"{prefix}projects/{record['slug']}/"]
            for origin in (directory, story):
                if not any(urljoin(origin.canonical, ref) == article.canonical for ref in origin.links):
                    errors.append(f"{origin.canonical} missing link to {route}")
        for entry in ET.parse(xml).getroot():
            pairs[entry.findtext("{*}loc")] = {v.get('hreflang'): v.get('href')
                                              for v in entry.findall('{*}link')}
    for path, page in pages.items():
        en = path.startswith("en/")
        stem = path.removeprefix("en/")
        lang = "en" if en else "zh"
        other = stem if en else "en/" + stem
        root = "https://intellirobotics.github.io" + PREFIX
        if other in pages:
            def external(page):
                return {ref for ref in page.links if ref.startswith("https://")
                        and not ref.startswith(root)}
            if [src for src, _ in page.figures] != [src for src, _ in pages[other].figures]:
                errors.append(f"{path} original figures disagree between languages")
            if external(page) != external(pages[other]):
                errors.append(f"{path} external source links disagree between languages")
        if page.locale != lang or page.canonical != root + path:
            errors.append(f"{path} language/canonical: {page.locale}, {page.canonical}")
        if page.duplicates:
            errors.append(f"{path} duplicate IDs: {page.duplicates}")
        if page.other != PREFIX + other or other not in pages:
            errors.append(f"{path} translation: {page.other}, expected {PREFIX + other}")
        if pairs.get(page.canonical) != {"en": root + "en/" + stem, "zh": root + stem}:
            errors.append(f"{path} invalid translation in sitemap")
        prefix = "en/" if en else ""
        if stem == "cases/":
            for p in projects:
                dest = f"{PREFIX}{prefix}projects/{p['slug']}/"
                if dest not in page.links or f"p-{p['id']}" not in page.ids or not any(
                        url.endswith(f"projectId={p['id']}") for url in page.links):
                    errors.append(f"{path} missing project or source: {p['id']}")
        if stem == "rules/categories/":
            for p in library.values():
                if p["category_example"]:
                    target = root + prefix + "projects/" + p["slug"] + "/"
                    entries = [ref for ref in page.links if urljoin(page.canonical, ref).split("?")[0] == target]
                    if len(entries) < 2 or f"example-{p['id']}" not in page.ids:
                        errors.append(f"{path} missing story links for {p['code']}")
        if stem.startswith("projects/"):
            if not {"story", "design", "findings", "takeaway", "sources", "related"} <= page.ids:
                errors.append(f"{path} incomplete article")
            record = next((p for p in library.values() if stem == f"projects/{p['slug']}/"), None)
            if not record or not any(ref.endswith(f"projectId={record['id']}") for ref in page.links):
                errors.append(f"{path} missing or mismatched source")
        for href in page.links:
            links += 1
            u = urlsplit(urljoin(root + path, href))
            if u.netloc != "intellirobotics.github.io":
                if u.scheme != "https":
                    errors.append(f"{path} unexpected protocol {href}")
                continue
            part = unquote(u.path).removeprefix(PREFIX)
            if not u.path.startswith(PREFIX) or not (site / part).exists():
                errors.append(f"{path} broken link {href}")
            if u.fragment and part in pages and unquote(u.fragment) not in pages[part].ids:
                errors.append(f"{path} missing anchor {href}")
    if errors:
        raise ValueError(f"{len(errors)} release errors\n" + "\n".join(errors[:25]))
    print(f"Verified {len(pages)} pages, {len(library)} bilingual stories, {len(projects)} project cards, {links} link references.")
