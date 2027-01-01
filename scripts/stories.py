"""Read bilingual project stories and build standalone, searchable articles."""
from html import escape
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
FIELDS = ("headline", "opening", "design_heading", "design", "findings_heading", "findings", "takeaway")


def read_json(path):
    return json.loads(path.read_text("utf-8"))


def read_library(projects):
    subjects = read_json(DATA / "categories-zh.json")
    all_projects = projects + read_json(DATA / "examples.json")
    category_ids = {
        int(value) for value in re.findall(r'#example-(\d+)', (ROOT / "docs/zh/rules/categories.md").read_text('utf-8'))
    }
    library = {}
    for p in all_projects:
        key = f"{p['year']}-{p['code'].lower()}"
        if not re.fullmatch(r"\d{4}-[a-z]{4}\d{3}[a-z]?", key):
            raise ValueError(f"Invalid project code {key}")
        p["slug"] = key
        p["category_example"] = p["id"] in category_ids
        p["subject_zh"] = subjects[p["category"]]
        project = read_json(DATA / "stories" / (key + ".json"))
        if p["id"] in library or p["id"] != project["id"]:
            raise ValueError(f"Duplicate or inconsistent project ID at {key}")
        for lang in ("zh", "en"):
            entry = project[lang]
            if any(not entry.get(field, "").strip() for field in FIELDS):
                raise ValueError(f"Incomplete {lang} article at {key}")
        if "chart" in project:
            chart = project["chart"]
            if chart["maximum"] <= 0 or any(
                    not 0 <= row["value"] <= chart["maximum"] for row in chart["rows"]):
                raise ValueError(f"Invalid chart range for {key}")
        p["story"] = project
        library[p["id"]] = p
    if len({p["slug"] for p in library.values()}) != len(library):
        raise ValueError("Every article needs a distinct year and booth number")
    if not category_ids <= library.keys() or len(category_ids) != 22:
        raise ValueError("Check the story links for the 22 category examples")
    if {f.stem for f in (DATA / "stories").glob("*.json")} != {p["slug"] for p in library.values()}:
        raise ValueError("The story files and declared project list disagree")
    for p in library.values():
        links = p["story"]["related"]
        if len(set(links)) != 2 or p["id"] in links or not set(links) <= library.keys():
            raise ValueError(f"Check related reading for {p['slug']}")
    return library


def write_articles(dest, lang, library, template, sources):
    pages = dest / "projects"
    pages.mkdir(exist_ok=True)
    for p in library.values():
        story = p["story"][lang]
        title = f"{p['code']} · {story['headline']}"
        meta = [
            "---",
            "title: " + json.dumps(title, ensure_ascii=False),
            "description: " + json.dumps(story["opening"], ensure_ascii=False),
            "hide:", "  - navigation", "  - toc", "  - footer", "---", ""
        ]
        body = template.render(
            p=p, s=story, lang=lang, zh=lang == "zh",
            root="/ISEFRobot/" + ("en/" if lang == "en" else ""),
            sources=sources, related=[library[i] for i in p["story"]["related"]],
            t=lambda a, b: a if lang == "zh" else b,
        )
        (pages / (p["slug"] + ".md")).write_text("\n".join(meta) + "\n" + body + "\n", "utf-8")


def index_articles(path, lang, library):
    """Expose one full result per project even when a search engine skips raw HTML."""
    data = read_json(path)
    entries = [e for e in data["items"] if not e["location"].startswith("projects/")]
    anchor = next(i for i, e in enumerate(entries) if e["location"] == "cases/")
    overview = entries[anchor]
    overview["text"] = overview["text"].partition("</p>")[0] + "</p>"
    articles = []
    for p in library.values():
        story = p["story"][lang]
        name = p.get(lang, {}).get("name", "")
        text = " ".join([str(p["year"]), name, p["by"], p["title"], p["category"],
                         p["subject_zh"], *(story[k] for k in FIELDS[1:])])
        articles.append({
            "level": 1, "location": f"projects/{p['slug']}/",
            "title": f"{p['code']} · {story['headline']}",
            "text": f"<p>{escape(text)}</p>",
            "path": ["项目故事" if lang == "zh" else "Project stories"], "tags": [],
        })
    entries[anchor+1:anchor+1] = articles
    data["items"] = entries
    path.write_text(json.dumps(data, ensure_ascii=False, separators=(",", ":")), "utf-8")
