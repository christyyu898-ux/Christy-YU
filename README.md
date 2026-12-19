# Christy-YU Portfolio

使用 **FastAPI + Jinja2 + Markdown** 打造的個人作品集網站，專為 **GitHub + Vercel** 無資料庫自動部署設計。

## 目錄結構

- `api/index.py`：FastAPI 後端進入點（Vercel Serverless Function）
- `content/projects/*.md`：作品集 Markdown 檔案（1 個檔案 = 1 個作品）
- `templates/`：Jinja2 HTML 模板
- `static/`：CSS、JavaScript 與封面圖片
- `vercel.json`：Vercel 部署與路由設定

## 本地啟動

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
uvicorn api.index:app --reload
```

啟動後開啟 http://127.0.0.1:8000 即可預覽。

## 如何新增或修改作品

1. 在 `content/projects/` 新增一個 `.md` 檔案，例如 `04-my-project.md`。
2. 填入 Frontmatter 欄位：

```markdown
---
title: "作品名稱"
slug: "my-project"
category: "網頁"
date: "2026-12-20"
summary: "一句話簡短介紹這個作品。"
cover: "/static/images/cover-my-project.svg"
tags: ["Python", "FastAPI"]
demo_url: "https://example.com"
github_url: "https://github.com/your-name/your-repo"
featured: true
---

在這裡用 Markdown 撰寫詳細的作品介紹、背景、技術與心得。
```

3. 將圖片放到 `static/images/`（支援 SVG / PNG / JPG / WebP）。
4. `git add .`、`git commit -m "新增作品"`、`git push`，Vercel 就會自動重新部署上線。

## 部署到 Vercel

1. 在 GitHub 建立一個空白 Repository。
2. 推送本專案到 GitHub：
   ```powershell
   git remote add origin https://github.com/<你的帳號>/<你的repo名稱>.git
   git branch -M main
   git push -u origin main
   ```
3. 前往 [vercel.com](https://vercel.com) 使用 GitHub 登入 → **Add New Project** → **Import** 這個 Repository → 點擊 **Deploy**。
