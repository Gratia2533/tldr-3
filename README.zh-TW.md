<p align="center">
  <a href="tldr-3"><img src="https://img.shields.io/badge/skill-tldr--3-24292f?style=flat-square&labelColor=555" alt="skill: tldr-3"></a>
  &nbsp;
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-24292f?style=flat-square&labelColor=555&logo=github&logoColor=white" alt="license: MIT"></a>
</p>

<p align="center">
  <a href="README.md">English</a> | <strong>繁體中文</strong>
</p>

# tldr-3

通用的 Agent Skill，用**三分法則**、**三輪 Chain of Density** 與**嚴格依來源接地**，產出結構清楚、不憑空添加的摘要。

適用任何支援標準 Agent Skills 格式（`SKILL.md`）的代理，零額外相依、不綁定特定產品。

## 核心特色

- **預設決策模式：** 一句結論，加上三個結構化重點（核心發現、證據或影響、後續行動或風險）。
- **高精確文件自動改走三維格式：** 合約、規格與論文會改成三個固定面向（範圍、條件與數據、例外與風險），並附行內出處。
- **三輪 Chain of Density：** 支援固定篇幅的超高密度壓縮，同時維持可讀性。
- **依原文語言、嚴格接地：** 自動使用與輸入相同的語言，保留精確數字與術語，缺漏處標明「原文未提及」，不自行補寫。

## 安裝

用 Skills CLI：

```bash
npx skills add Gratia2533/tldr-3
```

或把 `tldr-3` 資料夾複製到你使用的代理會讀取的 skills 目錄。常見位置例如：

- 通用／多代理：`~/.agents/skills/tldr-3`
- Claude Code：`~/.claude/skills/tldr-3`
- Codex：`~/.codex/skills/tldr-3`
- Cursor：專案或使用者的 skills 資料夾（實際路徑依 Cursor 版本與設定為準）

複製後請開新 session，或依該代理的方式重新載入 skills。

```bash
git clone git@github.com:Gratia2533/tldr-3.git
cp -R tldr-3/tldr-3 ~/.agents/skills/tldr-3
```

HTTPS 的話把 clone 網址改成 `https://github.com/Gratia2533/tldr-3.git`。

## 使用方式

貼上文字，或指向一份文件，然後說例如：

- `摘要` / `總結` / `重點整理` / `TL;DR`
- `Summarize this` / `Key takeaways`
- `用 CoD 壓縮成一段執行摘要`

Skill 會自動選擇模式：預設是決策摘要；合約、法律條款、RFC、技術規格、合規政策與學術論文改走三維格式；若明確要求超高密度摘要、執行卡或 Chain of Density，則使用三輪壓縮。

完整的路由規則、輸出結構與注意事項見 [`tldr-3/SKILL.md`](tldr-3/SKILL.md)。

## 內容

- `tldr-3/SKILL.md`：skill 說明、模式路由與接地規則
- `tests/check_skill.py`：輕量 frontmatter 檢查（複製安裝 `tldr-3/` 時不需要）

## 執行檢查

```bash
python3 tests/check_skill.py
```

## 授權

以 [MIT License](LICENSE) 釋出。Copyright (c) 2026 Gratia.
