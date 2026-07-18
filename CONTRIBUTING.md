# Contributing

Thanks for your interest! This repository packages one shared Agent Skill for
Claude Code, Codex Desktop, and Grok under `skills/sansheng-distill/`.

## Setup

```bash
git clone https://github.com/sandypoli-boop/sansheng-distill.git
cd sansheng-distill
git config core.hooksPath .githooks   # enable the redact-guard pre-commit hook
```

## Adding or changing a skill

- Each skill lives in `skills/<name>/` with its own `SKILL.md` containing
  `name` and `description` frontmatter. Keep detailed execution material in
  that skill's `references/`, `scripts/`, and `templates/` directories.
- Keep secrets out of the code: read keys from environment variables and ship a
  `.env.example` (names only). Read data paths from an env var, not a hard-coded
  absolute path.
- Run `pytest skills/sansheng-distill/scripts/tests`,
  `python skills/sansheng-distill/scripts/agent_smoke.py`, and both plugin
  validators before opening a PR.

## Pull requests

- Keep each PR focused on one skill / one change.
- Fill in the PR template checklist.
- The maintainer reviews and versions releases (single semver version for the
  whole repo).

## License

By contributing, you agree that your contributions are licensed under the
project's [MIT License](LICENSE).
