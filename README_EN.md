# sansheng-distill Remake

Turn EPUB, PDF, TXT, AZW3, MOBI, or a video series into a sourced, chapter-aware, single-file interactive knowledge page.

[中文](./README.md) · [English](./README_EN.md) · [Attribution](./ATTRIBUTION.md) · [Changelog](./CHANGELOG.md)

> [!IMPORTANT]
> This is an unofficial community remake maintained by **Kiasma1**. It is not original work by the current GitHub account. The original project, core method, branding, and foundational implementation were created by **叁笙 (sansheng)**. The original copyright and MIT license are preserved. See [ATTRIBUTION.md](./ATTRIBUTION.md).

<p align="center">
  <img src="assets/demo.gif" alt="sansheng-distill interactive output demo" width="100%">
  <br>
  <sub>Collection demo: idea evolution, concept drift, recurring themes, and cross-book links</sub>
</p>

## What it is

`sansheng-distill` is not a plain summarizer. It packages a book into an auditable knowledge asset:

- Diagnose source quality before extraction or OCR.
- Build claims, concepts, rules, models, tensions, and critique in Pass 1.
- Return to the source in Pass 2 for chapter-level examples, numbers, argument chains, and short excerpts.
- Render one self-contained HTML file that works without a server.
- Validate structure and behavior with static contracts plus Playwright smoke tests.
- Optionally enrich the page with author profiles, reviews, similar books, and opposing viewpoints; weak sources degrade to hidden blocks instead of fabricated content.

The boundary remains explicit: **AI distillation is a map, not a replacement for the original book.**

## Screenshots

These are screenshots of real generated pages, not mockups.

<table>
<tr>
<td width="50%"><img src="assets/01-at-a-glance.png" width="100%" alt="At a glance"><br><sub><b>At a glance</b>: napkin formula and causal skeleton.</sub></td>
<td width="50%"><img src="assets/02-mindmap.png" width="100%" alt="Interactive knowledge map"><br><sub><b>Knowledge map</b>: zoom, pan, and jump to a chapter.</sub></td>
</tr>
<tr>
<td><img src="assets/03-chapter-deep-read.png" width="100%" alt="Chapter deep read"><br><sub><b>Chapter deep read</b>: collapsed TOC and multi-open accordion.</sub></td>
<td><img src="assets/04-core-idea.png" width="100%" alt="Core claims"><br><sub><b>Core claims</b>: explanation, evidence, and evidence strength.</sub></td>
</tr>
<tr>
<td><img src="assets/05-action-checklist.png" width="100%" alt="Action list"><br><sub><b>Action list</b>: roadmap, decision rules, and mental models.</sub></td>
<td><img src="assets/06-critique.png" width="100%" alt="Critique"><br><sub><b>Critique</b>: evidence gaps, era limits, and opposing material.</sub></td>
</tr>
</table>

## What this remake adds

The remake preserves the original workflow and visual language while improving maintainability:

| Area | Remake addition |
| --- | --- |
| Multi-agent support | One shared Skill, scripts, and references for Claude Code, Codex Desktop, and Grok |
| Installation | Windows/macOS/Linux installers, `doctor.py`, `agent_smoke.py`, and environment examples |
| Reproducible smoke | A redistributable synthetic mini-book that tests conversion and page contracts without an LLM |
| Quality gates | Stronger checks for titles, source anchors, copyright limits, subviews, themes, and chapter navigation |
| Mind-map readability | Emoji no longer carry meaning alone; nodes expose Principle, Concept, and Rule labels plus a visible legend |
| Honest degradation | Optional enrichment blocks disappear when sources are weak or incomplete |
| Transparent attribution | README, manifests, LICENSE, and a dedicated attribution file separate the original author from the remake maintainer |

Current remake version: `0.4.0`.

## Output structure

Each book becomes one `{slug}.html` with five linked sections:

| Section | Content |
| --- | --- |
| ① At a glance | Cover, core question, napkin formula, causal sketch, clickable map, core claims, and soul visualization |
| ② Chapter deep read | Collapsed TOC, 800–1500 CJK-character chapter retellings, excerpts, and quote wall |
| ③ Critique | Verdict, argument chain, tensions, four critique zones, reviews, and viewpoint comparison |
| ④ Action list | Action loop, situational rules, mental models, and second-person self-checks |
| ⑤ Further reading | Similar books, reading path, author shelf, cross-domain names, and cross-book links |

## Five-minute smoke

```bash
git clone https://github.com/Kiasma1/sansheng-distill.git
cd sansheng-distill
python skills/sansheng-distill/scripts/smoke_mini_book.py
```

Success prints `PASS mini-book smoke`. The fixture is synthetic and redistributable. It tests conversion, repository layout, and static HTML contracts without invoking an LLM or including commercial book excerpts.

## Install

### Windows

```powershell
git clone https://github.com/Kiasma1/sansheng-distill.git
cd sansheng-distill
.\install.ps1 -Agent all
```

### macOS / Linux

```bash
git clone https://github.com/Kiasma1/sansheng-distill.git
cd sansheng-distill
./install.sh --agent all
```

The installers only install dependencies, register local plugins, and run diagnostics. Use `-DryRun` or `--dry-run` to preview actions.

Manual runtime setup:

```bash
pip install -r requirements.txt
playwright install chromium
python skills/sansheng-distill/scripts/doctor.py
python skills/sansheng-distill/scripts/agent_smoke.py
```

Calibre's `ebook-convert` is also required for `.azw3` and `.mobi`. Video workflows may additionally require `yt-dlp`, an ASR/subtitle tool, and a separate video-understanding capability.

## Use

Give a supported Agent the book path and ask:

```text
Use $sansheng-distill to distill this book into a self-contained interactive HTML page.
```

The complete Step 0–7 pipeline lives in [SKILL.md](./skills/sansheng-distill/SKILL.md); implementation contracts live under [references](./skills/sansheng-distill/references/).

## Configuration

```bash
cp .env.example .env
```

- `DISTILL_DATA_DIR`: corpus, distillation JSON, and HTML output directory.
- `GOOGLE_API_KEY`: optional video-understanding route.
- `AI_DOUYIN_API_KEY`: optional video transcription route.

Do not commit source books, `book.txt`, private comments, or secrets.

## Repository layout

```text
sansheng-distill/
├── .claude-plugin/
├── .codex-plugin/
├── examples/mini-book/
├── skills/sansheng-distill/
│   ├── SKILL.md
│   ├── references/
│   ├── scripts/
│   └── templates/
├── install.ps1 / install.sh
├── ATTRIBUTION.md
└── LICENSE
```

## Verification

```bash
python skills/sansheng-distill/scripts/doctor.py
python skills/sansheng-distill/scripts/agent_smoke.py
python skills/sansheng-distill/scripts/smoke_mini_book.py
pytest -q
```

Verify a real page:

```bash
python skills/sansheng-distill/scripts/verify_page.py \
  "distill-data/<slug>/<slug>.html" \
  --distill "distill-data/<slug>/distill.json" \
  --screenshot "distill-data/<slug>/_verify.png"
```

Only exit code `0` is considered complete.

## Known limits

- Output quality depends on a complete, legally obtained, readable source; scans and broken text layers need OCR.
- Network enrichment is optional and should disappear when reliable sources are unavailable.
- Browser-oriented topic grouping may not map one-to-one to every print edition's chapters.
- Generated pages must not be used to reconstruct or redistribute copyrighted books.

## Original author, remake, and license

| Role | Details |
| --- | --- |
| Original project and author | **sansheng-distill**, created by **叁笙 (sansheng)** |
| Original author's public channels | [sanshengai.top](https://sanshengai.top) · [Xiaoyuzhou](https://namecard.xiaoyuzhoufm.com/nnl8x) · [Weibo](https://weibo.com/u/7546221967) · [Xiaohongshu](https://www.xiaohongshu.com/user/profile/5c716b6d000000001000f5c4) |
| Remake maintenance | **Kiasma1**, responsible for compatibility, tests, docs, and interaction-readability changes in this repository |
| License | [MIT](./LICENSE), `Copyright (c) 2026 叁笙 (sansheng)` |

The original method, branding, and foundational implementation remain credited to the original author. This repository is not an official successor and does not claim that its maintainer created the original project. If you know the current canonical upstream repository, an Issue or PR with the link is welcome.

See [ATTRIBUTION.md](./ATTRIBUTION.md) for the complete boundary.

## Credits

The original project credits these influences; this remake preserves them:

- [crayon-ai/book-to-webpage](https://github.com/crayon-ai/book-to-webpage) (MIT), a major layout and visual reference.
- Li Jigang's book-distillation method, especially the back-of-the-napkin formula idea.
- Anthropic `frontend-design` and Baoyu `baoyu-design`, influences on frontend direction.

## License

[MIT](./LICENSE) © 2026 叁笙 (sansheng). Remake changes are distributed under the same license.
