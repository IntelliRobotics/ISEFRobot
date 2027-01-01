"""Assemble two independent Zensical search indexes under one Pages project."""
from __future__ import annotations

from html import escape
import json
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tomllib
from urllib.parse import urlsplit
from xml.etree import ElementTree as ET

from jinja2 import Environment, FileSystemLoader, StrictUndefined

from verify import verify

ROOT = Path(__file__).resolve().parents[1]
DEST = ROOT / "site" / "ISEFRobot"
WORK = ROOT / ".working"
CONFIGS = {"zh": "zensical.toml", "en": "zensical.en.toml"}
COMPONENTS = Environment(loader=FileSystemLoader(ROOT / "components"),
                         autoescape=True, undefined=StrictUndefined,
                         trim_blocks=True, lstrip_blocks=True)
SOURCES = {
    "2023-grand": "https://www.societyforscience.org/press-release/regeneron-isef-full-awards-2023/",
    "2024-grand": "https://www.societyforscience.org/press-release/regeneron-isef-2024-full-awards/",
    "2025-grand": "https://www.societyforscience.org/press-release/regeneron-isef-2025-full-awards/",
    "2025-special": "https://www.societyforscience.org/press-release/regeneron-isef-2025-special-awards-winners/",
    "2026-grand": "https://www.societyforscience.org/press-release/regeneron-isef-2026-full-awards/",
    "2026-special": "https://www.societyforscience.org/press-release/regeneron-isef-2026-special-awards-ceremony/",
}


def clean_build_folder(folder):
    """Rebuild only named, generated subdirectories of this checkout."""
    if folder.resolve() != folder or folder not in (WORK / "zh", WORK / "en", DEST):
        raise ValueError(f"Unexpected output directory: {folder}")
    if folder.exists():
        shutil.rmtree(folder)
    folder.mkdir(parents=True)


def expand(md, lang, projects):
    def render(match):
        return COMPONENTS.get_template(match[1]+".html").render(
            lang=lang, zh=lang == "zh", projects=projects, sources=SOURCES,
            t=lambda cn, en: cn if lang == "zh" else en)
    return re.sub(r"^<!-- include: ([a-z-]+) -->$", render, md, flags=re.MULTILINE)


def index_projects(path, lang, projects):
    """Turn the HTML catalogue into one searchable result per booth."""
    data = json.loads(path.read_text('utf-8'))
    items = data["items"]
    index = next(i for i, item in enumerate(items) if item["location"] == "cases/")
    overview = items[index]
    overview["text"] = overview["text"].partition("</p>")[0] + "</p>"
    entries = []
    for project in projects:
        detail = project[lang]
        text = " ".join(str(value) for value in (
            project["year"], project["category"], detail["finding"],
            detail["interpretation"], project["title"], project["by"]))
        entries.append({
            "level": 2, "location": f"cases/#p-{project['id']}",
            "title": f"{project['code']} · {detail['name']}",
            "text": f"<p>{escape(text)}</p>", "path": overview["path"], "tags": [],
        })
    items[index+1:index+1] = entries
    path.write_text(json.dumps(data, ensure_ascii=False, separators=(',', ':')), 'utf-8')


def compile_language(lang, projects):
    wd = WORK / lang
    clean_build_folder(wd)
    dest = wd / "docs"
    shutil.copyfile(ROOT / CONFIGS[lang], wd / "zensical.toml")
    shutil.copytree(ROOT / "overrides", wd / "overrides")
    shutil.copytree(ROOT / "assets", dest / "assets")
    originals = ROOT / "docs" / lang
    for page in sorted(originals.rglob("*.md")):
        target = dest / page.relative_to(originals)
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(expand(page.read_text("utf-8"), lang, projects), encoding="utf-8")
    subprocess.run([sys.executable, "-m", "zensical", "build", "--clean", "--strict"],
                   cwd=wd, check=True)
    index_projects(wd / "public" / "search.json", lang, projects)
    return wd / "public"


def main():
    projects = json.loads((ROOT / "data/projects.json").read_text("utf-8"))
    assert len({p["id"] for p in projects}) == len(projects)
    assert len({(p["year"], p["code"]) for p in projects}) == len(projects)
    for p in projects:
        assert p["evidence"] in ("sim", "part", "hybrid", "method")
        assert p["rank"] in (None, 1, 2, 3, 4)
        assert all(p[k]["name"] and p[k]["finding"] and p[k]["interpretation"] for k in CONFIGS)
        assert all(urlsplit(a["url"]).scheme == "https" for a in p.get("links", []))
    configs = {lang: tomllib.loads((ROOT / path).read_text("utf-8"))["project"]
               for lang, path in CONFIGS.items()}
    public = {lang: compile_language(lang, projects) for lang in CONFIGS}
    clean_build_folder(DEST)
    shutil.copytree(ROOT / "downloads", DEST / "downloads")
    for lang, compiled in public.items():
        target = DEST if lang == "zh" else DEST / "en"
        shutil.copytree(compiled, target, dirs_exist_ok=True)
        for page in compiled.rglob("*.html"):
            rel = page.relative_to(compiled)
            output = target / rel
            body = output.read_text("utf-8")
            # Zensical treats head alternates as site roots and fetches each sitemap.
            # Pair pages via the header and sitemap instead, with no extra requests.
            body = re.sub(r'<link rel="alternate" href="[^"]*" hreflang="[^"]+">', '', body)
            output.write_text(body, encoding="utf-8")
        sitemap = target / "sitemap.xml"
        scheme = "http://www.sitemaps.org/schemas/sitemap/0.9"
        xhtml = "http://www.w3.org/1999/xhtml"
        ET.register_namespace("", scheme)
        ET.register_namespace("xhtml", xhtml)
        tree = ET.parse(sitemap)
        for entry in tree.getroot():
            path = entry.findtext(f"{{{scheme}}}loc").removeprefix(configs[lang]["site_url"])
            for locale, conf in configs.items():
                ET.SubElement(entry, f"{{{xhtml}}}link", rel="alternate",
                              hreflang=locale, href=conf["site_url"] + path)
        ET.indent(tree)
        tree.write(sitemap, encoding="utf-8", xml_declaration=True)
    (DEST / ".nojekyll").touch()
    verify(DEST, projects)


if __name__ == "__main__":
    main()
