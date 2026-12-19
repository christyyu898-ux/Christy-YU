from pathlib import Path
from typing import Any

import markdown
import yaml
from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

BASE_DIR = Path(__file__).resolve().parent.parent
CONTENT_DIR = BASE_DIR / "content" / "projects"
TEMPLATES_DIR = BASE_DIR / "templates"
STATIC_DIR = BASE_DIR / "static"

# Centralized site copy (easy to extend for bilingual support later)
SITE_CONFIG: dict[str, Any] = {
    "brand": "Christy-YU",
    "title": "Christy-YU｜個人作品集",
    "description": "整理設計、網頁開發與實用小工具的創作紀錄。",
    "eyebrow": "Selected Works · 2026",
    "headline": "用細緻的排版與乾淨的程式，\n把日常靈感做成能被使用的作品。",
    "intro": "嗨，我是 Christy-YU。這裡記錄我近期的網頁專案、數位工具與視覺實驗，每一件作品都重視可讀性、溫度與恰到好處的互動。",
    "filter_all": "全部",
    "back_label": "返回作品集",
    "demo_label": "線上預覽",
    "github_label": "GitHub 原始碼",
    "footer_note": "© 2026 Christy-YU. Built with FastAPI & Markdown.",
    "empty_message": "目前沒有符合條件的作品。",
    "social_links": [
        {"label": "GitHub", "url": "https://github.com/"},
        {"label": "Email", "url": "mailto:hello@example.com"},
    ],
}

app = FastAPI(title=SITE_CONFIG["title"])
app.mount("/static", StaticFiles(directory=str(STATIC_DIR)), name="static")
templates = Jinja2Templates(directory=str(TEMPLATES_DIR))


def parse_markdown_file(file_path: Path) -> dict[str, Any]:
    """Parse a Markdown file with YAML frontmatter into a project dict."""
    raw = file_path.read_text(encoding="utf-8")
    frontmatter: dict[str, Any] = {}
    body = raw

    if raw.startswith("---"):
        parts = raw.split("---", 2)
        if len(parts) == 3:
            parsed = yaml.safe_load(parts[1])
            if isinstance(parsed, dict):
                frontmatter = parsed
            body = parts[2].strip()

    html_content = markdown.markdown(
        body,
        extensions=["fenced_code", "tables", "toc", "nl2br"],
    )

    slug = str(frontmatter.get("slug") or file_path.stem)
    date_val = frontmatter.get("date", "")
    tags = frontmatter.get("tags", [])
    if not isinstance(tags, list):
        tags = [str(tags)]

    return {
        "slug": slug,
        "title": str(frontmatter.get("title") or slug),
        "category": str(frontmatter.get("category") or "其他"),
        "date": str(date_val),
        "summary": str(frontmatter.get("summary") or ""),
        "cover": str(frontmatter.get("cover") or ""),
        "tags": [str(t) for t in tags],
        "demo_url": str(frontmatter.get("demo_url") or ""),
        "github_url": str(frontmatter.get("github_url") or ""),
        "featured": bool(frontmatter.get("featured", False)),
        "body_html": html_content,
        "source_file": file_path.name,
    }


def load_projects() -> list[dict[str, Any]]:
    """Load and sort all Markdown projects (newest first)."""
    if not CONTENT_DIR.exists():
        return []

    projects = [
        parse_markdown_file(path)
        for path in sorted(CONTENT_DIR.glob("*.md"))
    ]
    projects.sort(key=lambda item: item["date"], reverse=True)
    return projects


@app.get("/", response_class=HTMLResponse)
async def home(request: Request) -> HTMLResponse:
    projects = load_projects()
    categories: list[str] = []
    for project in projects:
        cat = project["category"]
        if cat and cat not in categories:
            categories.append(cat)

    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={
            "site": SITE_CONFIG,
            "projects": projects,
            "categories": categories,
            "page_title": SITE_CONFIG["title"],
        },
    )


@app.get("/projects/{slug}", response_class=HTMLResponse)
async def project_detail(request: Request, slug: str) -> HTMLResponse:
    projects = load_projects()
    target = next((p for p in projects if p["slug"] == slug), None)
    if target is None:
        raise HTTPException(status_code=404, detail="找不到這個作品")

    current_idx = projects.index(target)
    next_project = projects[(current_idx + 1) % len(projects)] if len(projects) > 1 else None

    return templates.TemplateResponse(
        request=request,
        name="project.html",
        context={
            "site": SITE_CONFIG,
            "project": target,
            "next_project": next_project,
            "page_title": f"{target['title']}｜{SITE_CONFIG['brand']}",
        },
    )


@app.get("/api/health")
async def health_check() -> dict[str, str]:
    return {"status": "ok"}
