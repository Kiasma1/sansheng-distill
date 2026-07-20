# Changelog

## 0.4.0 — community remake refresh

### Changed
- Rewrote the Chinese and English README around the current `Kiasma1` community remake, with real screenshots, current install commands, repository structure, validation steps, and explicit ownership boundaries.
- Replaced stale upstream GitHub URLs with the current remake repository while retaining the original author's name, site, copyright, and MIT license.
- Made mind-map support categories readable without decoding emoji alone: `🧠 原理`, `💡 概念`, and `⚖️ 规则`, plus an always-visible legend.

### Added
- Playwright verification gates that assert rendered mind-map category labels and the full legend are actually visible.

### Attribution
- This release is a remake maintenance release, not a claim of original authorship. See `ATTRIBUTION.md`.

## 0.3.1 — polish (rehost)

### Added
- `examples/mini-book/` — original short demo text + frozen `showcase.html` (not a commercial book excerpt)
- `skills/sansheng-distill/scripts/smoke_mini_book.py` — convert + static verify smoke (no LLM)
- `test-prompts.json` — standard trigger prompts for agents
- `ATTRIBUTION.md` — **explicit non-authorship / original author declaration** for this GitHub rehost

### Docs
- README: Fast Path (5-minute smoke), attribution banner, corrected public-install narrative for rehost

### Note
- Full Step1–Step7 distillation still requires an Agent runtime; smoke only proves convert pipeline + HTML contract lint.
