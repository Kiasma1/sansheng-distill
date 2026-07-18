#!/usr/bin/env bash
set -euo pipefail

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SKILL_ROOT="$REPO_ROOT/skills/sansheng-distill"
PLUGIN_NAME="sansheng-distill"
MARKETPLACE_NAME="sansheng-distill-marketplace"
AGENTS="all"
SKIP_DEPS=0
SKIP_BROWSER=0
DRY_RUN=0

usage() {
  echo "Usage: ./install.sh [--agent all|claude|codex|grok[,..]] [--skip-dependencies] [--skip-browser] [--dry-run]"
}

run() {
  if [[ "$DRY_RUN" == 1 ]]; then
    printf '[dry-run]'
    printf ' %q' "$@"
    printf '\n'
  else
    "$@"
  fi
}

while [[ $# -gt 0 ]]; do
  case "$1" in
    --agent) AGENTS="$2"; shift 2 ;;
    --skip-dependencies) SKIP_DEPS=1; shift ;;
    --skip-browser) SKIP_BROWSER=1; shift ;;
    --dry-run) DRY_RUN=1; shift ;;
    -h|--help) usage; exit 0 ;;
    *) echo "Unknown option: $1" >&2; usage; exit 2 ;;
  esac
done

[[ -f "$SKILL_ROOT/SKILL.md" ]] || { echo "Invalid checkout: missing SKILL.md" >&2; exit 2; }
command -v python >/dev/null || { echo "python is required" >&2; exit 2; }

if [[ "$SKIP_DEPS" == 0 ]]; then
  run python -m pip install -r "$REPO_ROOT/requirements.txt"
  [[ "$SKIP_BROWSER" == 1 ]] || run python -m playwright install chromium
fi

if [[ "$AGENTS" == "all" ]]; then AGENTS="claude,codex,grok"; fi
IFS=',' read -r -a selected <<< "$AGENTS"

for agent in "${selected[@]}"; do
  case "$agent" in
    claude)
      command -v claude >/dev/null || { echo "claude not found" >&2; exit 2; }
      if ! run claude plugin marketplace add "$REPO_ROOT" --scope user; then
        run claude plugin marketplace update "$MARKETPLACE_NAME" || true
      fi
      run claude plugin install "$PLUGIN_NAME@$MARKETPLACE_NAME" --scope user
      ;;
    codex)
      plugin_parent="$HOME/plugins"
      plugin_target="$plugin_parent/$PLUGIN_NAME"
      if [[ "$DRY_RUN" == 1 ]]; then
        echo "[dry-run] ln -s $REPO_ROOT $plugin_target"
      else
        mkdir -p "$plugin_parent"
        if [[ -L "$plugin_target" ]]; then
          [[ "$(cd "$(dirname "$plugin_target")" && readlink "$plugin_target")" == "$REPO_ROOT" ]] || {
            echo "Codex plugin target points elsewhere: $plugin_target" >&2; exit 2;
          }
        elif [[ -e "$plugin_target" ]]; then
          echo "Codex plugin target already exists and is not a symlink: $plugin_target" >&2; exit 2
        else
          ln -s "$REPO_ROOT" "$plugin_target"
        fi
      fi
      marketplace="$HOME/.agents/plugins/marketplace.json"
      if [[ "$DRY_RUN" == 1 ]]; then
        run python "$SKILL_ROOT/scripts/update_marketplace.py" --marketplace "$marketplace" --dry-run
      else
        run python "$SKILL_ROOT/scripts/update_marketplace.py" --marketplace "$marketplace"
      fi
      if command -v codex >/dev/null; then
        run codex plugin add "$PLUGIN_NAME@personal" || echo "Codex plugin staged; install it from Codex Desktop after restart." >&2
      else
        echo "Codex plugin staged; install it from Codex Desktop after restart." >&2
      fi
      ;;
    grok)
      command -v grok >/dev/null || { echo "grok not found" >&2; exit 2; }
      run grok plugin install "$REPO_ROOT" --trust || run grok plugin update "$PLUGIN_NAME"
      ;;
    *) echo "Unsupported agent: $agent" >&2; exit 2 ;;
  esac
done

run python "$SKILL_ROOT/scripts/doctor.py"
echo "Installation complete. Restart the selected agent and open a new task."
