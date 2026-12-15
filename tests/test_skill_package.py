"""Structural checks that keep the skill installable in Claude Code, claude.ai and Codex."""
from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def frontmatter(path: Path) -> str:
    text = path.read_text(encoding="utf-8")
    match = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    assert match, f"{path.name} must start with YAML frontmatter"
    return match.group(1)


def test_skill_frontmatter() -> None:
    fm = frontmatter(ROOT / "SKILL.md")
    name = re.search(r"^name:\s*(\S+)\s*$", fm, re.M)
    assert name and name.group(1) == "im-human"
    assert re.match(r"^[a-z0-9-]{1,64}$", name.group(1))
    assert re.search(r"^description:", fm, re.M)
    # claude.ai rejects descriptions over 1024 characters
    desc = fm.split("description:", 1)[1]
    desc = re.sub(r"^\s*\|-?\s*\n", "", desc)
    assert 0 < len(" ".join(line.strip() for line in desc.splitlines())) <= 1024


def test_referenced_files_exist() -> None:
    skill = (ROOT / "SKILL.md").read_text(encoding="utf-8")
    for ref in set(re.findall(r"`((?:references|scripts|prompts)/[^`\s]+)`", skill)):
        assert (ROOT / ref).exists(), f"SKILL.md references missing file {ref}"


def test_openai_agent_yaml() -> None:
    text = (ROOT / "agents" / "openai.yaml").read_text(encoding="utf-8")
    for key in ("interface:", "display_name:", "short_description:", "default_prompt:"):
        assert key in text


def test_chatgpt_custom_instructions_fit() -> None:
    # ChatGPT custom-instruction boxes are limited to 1,500 characters each.
    body = (ROOT / "prompts" / "chatgpt-custom-instructions.md").read_text(encoding="utf-8")
    assert len(body) <= 3000
