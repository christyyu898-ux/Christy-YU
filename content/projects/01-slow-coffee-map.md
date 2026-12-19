---
title: "慢活咖啡地圖"
slug: "slow-coffee-map"
category: "網頁"
date: "2026-12-10"
summary: "收錄安靜、適合閱讀與工作的獨立咖啡館，以溫暖色調與清晰標籤打造無壓力瀏覽體驗。"
cover: "/static/images/cover-coffee.svg"
tags: ["Python", "FastAPI", "UI 設計"]
demo_url: "https://example.com/slow-coffee"
github_url: "https://github.com/"
featured: true
---

## 專案緣起

每次想找一間不限時、有自然光、插座夠用的咖啡館，總是得在好幾個評論頁面間反覆切換。這個小專案把日常私藏的口袋名單整理成乾淨的瀏覽介面。

## 核心設計重點

- **柔和紙感介面**：選用低飽和的米白底色與深墨字體，長時間閱讀不刺眼。
- **情境式篩選**：用「安靜閱讀」、「插座友善」、「自然光」取代繁雜的進階表單。
- **輕量資料維護**：所有店家資料皆透過 Markdown 與 Frontmatter 管理，新增一筆只需幾秒鐘。

## 技術架構

| 層級 | 選用工具 | 說明 |
| :--- | :--- | :--- |
| 後端 | FastAPI | 路由清楚、啟動快速，適合 Serverless 部署 |
| 模板 | Jinja2 | 保持前端純粹與高可讀性 |
| 樣式 | CSS Variables | 統一色票、間距與字體階層 |
| 部署 | Vercel | 連接 GitHub 後每次 push 自動更新 |

> 這個範例檔案位於 `content/projects/01-slow-coffee-map.md`，你可以直接修改內容或複製新增自己的作品。
