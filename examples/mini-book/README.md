# Mini-book smoke fixture

Original short text for **installation / pipeline smoke only**.

- Not a commercial book excerpt
- Safe to redistribute with this repository
- Used by `scripts/smoke_mini_book.py`

## What smoke proves

| Step | What runs | What success means |
|---|---|---|
| Step0-B | `convert_book.py` on `source.txt` | `book.txt` + `diagnose.json` written, exit 0 |
| Layout | plugin layout checks | skill / references / templates present |
| Showcase | static `verify_page.py --skip-interact` | frozen demo HTML still satisfies signature contracts |

Full Step1–Step7 distillation still needs an Agent (LLM). Smoke deliberately does **not** invent a fake full distill of a real book.

## Run

From repo root:

```bash
python skills/sansheng-distill/scripts/smoke_mini_book.py
# Windows PowerShell same command
```

Optional outdir:

```bash
python skills/sansheng-distill/scripts/smoke_mini_book.py --outdir /tmp/tiny-compass-smoke
```
