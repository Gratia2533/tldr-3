<p align="center">
  <a href="tldr-3"><img src="https://img.shields.io/badge/skill-tldr--3-24292f?style=flat-square&labelColor=555" alt="skill: tldr-3"></a>
  &nbsp;
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-24292f?style=flat-square&labelColor=555&logo=github&logoColor=white" alt="license: MIT"></a>
</p>

<p align="center">
  <strong>English</strong> | <a href="README.zh-TW.md">繁體中文</a>
</p>

# tldr-3

A general-purpose Agent Skill for structured, grounded summarization built on the **Rule of Three**, **3-round Chain of Density**, and **strict source grounding**.

It works with any agent that supports the standard Agent Skills layout (`SKILL.md`) and has no third-party dependencies.

## Highlights

- **Default Decision Mode:** one-sentence conclusion plus three structured key points (finding, evidence or impact, next actions or risks).
- **Auto-routing for high-precision documents:** switches to a three-dimension risk-proof format (scope, conditions and data, exceptions and risks) with inline citations for contracts, specifications, and papers.
- **3-round Chain of Density:** supports fixed-slot ultra-dense compression without sacrificing readability.
- **Language-adaptive and grounded:** matches the input language automatically, preserves exact numbers and terms, and marks missing information instead of inventing it.

## Install

With the Skills CLI:

```bash
npx skills add Gratia2533/tldr-3
```

Or copy the `tldr-3` folder into the skills directory your agent reads. Common locations include:

- Generic / multi-agent: `~/.agents/skills/tldr-3`
- Claude Code: `~/.claude/skills/tldr-3`
- Codex: `~/.codex/skills/tldr-3`
- Cursor: the project's or the user's skills folder (the exact path depends on your Cursor version and settings)

Then start a new session, or reload skills in whatever way your agent expects.

```bash
git clone git@github.com:Gratia2533/tldr-3.git
cp -R tldr-3/tldr-3 ~/.agents/skills/tldr-3
```

For HTTPS, clone `https://github.com/Gratia2533/tldr-3.git` instead.

## Usage

Paste text or point to a document and say any of:

- `摘要` / `總結` / `重點整理` / `TL;DR`
- `Summarize this` / `Key takeaways`
- `用 CoD 壓縮成一段執行摘要`

The skill routes automatically: Decision Summary is the default; contracts, legal terms, RFCs, technical specifications, compliance policies, and academic papers use the three-dimension format; an explicit request for an ultra-dense summary, executive card, or Chain of Density uses three-round compression.

Full routing rules, output structure, and gotchas are in [`tldr-3/SKILL.md`](tldr-3/SKILL.md).

## Contents

- `tldr-3/SKILL.md` — skill instructions, mode routing, and grounding rules
- `tests/check_skill.py` — light frontmatter check (not needed when copying `tldr-3/` into a skills folder)

## Running Checks

```bash
python3 tests/check_skill.py
```

## License

Released under the [MIT License](LICENSE). Copyright (c) 2026 Gratia.
