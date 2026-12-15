# Notes for coding agents (Codex, Claude Code, etc.)

- `SKILL.md` is the single source of truth for the skill's behavior. `prompts/` holds condensed copies for ChatGPT; keep them in sync when the contract changes.
- `scripts/audit_ai_flavor.py` must stay a single stdlib-only Python file (3.10+). It is shipped inside the skill zip and run on machines with no extra packages.
- Run `python -m pytest -q` before proposing changes. Every new rule needs a positive case in `tests/test_audit.py::test_rule_fires`; never weaken `test_plain_text_passes`.
- Term lists include both Traditional and Simplified forms on purpose. Do not "clean up" the Simplified entries.
- Prose you add to this repo (docs, changelog) should pass `python scripts/audit_ai_flavor.py <file>`; the banned-term reference files are expected to fail and are excluded.
- Scope is Taiwan Traditional Chinese and English only.
