"""Read bilingual project stories and build standalone, searchable articles."""
import csv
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


def write_landing_counts(dest, projects):
    """Keep both downloads and the landing chart on the same Table 19 counts."""
    for project in projects:
        data = project["story"].get("landing")
        if not data:
            continue
        total, counts = data["trials"], data["successes"]
        if total <= 0 or len(counts) != 10 or not all(0 <= n <= total for n in counts):
            raise ValueError(f"Invalid landing counts for {project['slug']}")
        reported = data["reported_percent"]
        report = next(link["url"] for link in project["links"] if link.get("quick") == "report")
        for lang, header in [
            ("zh", ["修正距离分组（米）", "成功次数", "表中测试次数", "推算失败次数",
                    "表列成功率", "按计数重算成功率", "报告第 27 页表 19", "说明"]),
            ("en", ["Correction (m)", "Successful", "Trials listed", "Failures by subtraction",
                    "Reported rate", "Recalculated rate", "Report p. 27, Table 19", "Note"]),
        ]:
            note = ("分组汇总。第 26 页写 58 次，表中分母合计为 150。未提供逐次记录。" if lang == "zh" else
                    "Grouped counts only. Page 26 says 58 runs. The table denominators sum to 150. No per-run records.")
            path = dest / f"{project['slug']}-table19-{lang}.csv"
            with path.open("w", newline="", encoding="utf-8-sig") as out:
                writer = csv.writer(out)
                writer.writerow(header)
                for i, (success, value) in enumerate(zip(counts, reported, strict=True)):
                    if abs(float(value) - success / total * 100) > 0.01:
                        raise ValueError(f"Check the reported percentage in landing row {i + 1}")
                    writer.writerow([f"{i * 100}–{(i + 1) * 100}", success, total, total - success,
                                     value + "%", f"{success / total:.2%}", report, note])


def index_articles(path, lang, library):
    """Expose one full result per project even when a search engine skips raw HTML."""
    data = read_json(path)
    entries = [e for e in data["items"] if not e["location"].startswith("projects/")]
    # Zensical uses the short navigation label as the search result title.
    analyses = {f"analysis/{p['slug']}/": p for p in library.values() if p.get("analysis")}
    for item in entries:
        project = analyses.get(item["location"])
        if project:
            item["title"] = f"{project['code']} · {project[lang]['name']}"
            item["text"] = escape(f"{project['by']} · {project['title']}")
    anchor = next(i for i, e in enumerate(entries) if e["location"] == "cases/")
    overview = entries[anchor]
    overview["text"] = overview["text"].partition("</p>")[0] + "</p>"
    articles = []
    for p in library.values():
        story = p["story"][lang]
        name = p.get(lang, {}).get("name", "")
        text = " ".join([str(p["year"]), name, p["by"], p["title"], p["category"],
                         p["subject_zh"], *(story[k] for k in FIELDS[1:])])
        if "landing" in p["story"]:
            text += " " + " ".join(" ".join(stage[lang]) for stage in p["story"]["landing"]["stages"])
            text += " " + " ".join(link[lang] for link in p["links"])
        articles.append({
            "level": 1, "location": f"projects/{p['slug']}/",
            "title": f"{p['code']} · {story['headline']}",
            "text": f"<p>{escape(text)}</p>",
            "path": ["项目故事" if lang == "zh" else "Project stories"], "tags": [],
        })
    entries[anchor+1:anchor+1] = articles
    data["items"] = entries
    path.write_text(json.dumps(data, ensure_ascii=False, separators=(",", ":")), "utf-8")
