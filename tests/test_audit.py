"""Regression tests for scripts/audit_ai_flavor.py.

Run with:  python -m pytest -q
"""
from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import audit_ai_flavor as audit  # noqa: E402

SCRIPT = ROOT / "scripts" / "audit_ai_flavor.py"


def rules(text: str) -> set[str]:
    return {f["rule"] for f in audit.audit_text(text)["findings"]}


@pytest.mark.parametrize(
    "text, rule",
    [
        ("這是一個很好的問題！我們看一下。", "assistant_opener_closer"),
        ("當然！這就幫你處理。", "assistant_opener_closer"),
        ("如果你還有其他問題，歡迎再問。", "assistant_opener_closer"),
        ("希望這對你有幫助。", "assistant_route_marker"),
        ("本質上這是一個流程問題。", "essence_claim"),
        ("這不是工具問題，而是流程問題。", "binary_contrast"),
        ("首先打開設定，其次按下儲存。", "rigid_enumeration"),
        ("我們對方案進行了深入的討論。", "progressive_verb_shell"),
        ("這個模組扮演著重要的角色。", "translationese"),
        ("隨著人工智慧的發展，大家都在用。", "trend_opener"),
        ("总的来说，这个方案可行。", "lecture_marker"),
        ("It's worth noting that the cache is cold.", "en_throat_clearing"),
        ("Certainly! Here is the fix.", "en_throat_clearing"),
        ("This plays a crucial role in the build.", "en_inflation"),
        ("We leverage a seamless pipeline.", "en_banned_words"),
    ],
)
def test_rule_fires(text: str, rule: str) -> None:
    assert rule in rules(text)


@pytest.mark.parametrize(
    "text",
    [
        "昨天把快取清掉，建置從八分鐘降到兩分鐘。",
        "我反對這個做法，成本多一倍，維護的人只有一個。",
        "The build dropped from eight minutes to two after we cleared the cache.",
    ],
)
def test_plain_text_passes(text: str) -> None:
    result = audit.audit_text(text)
    assert result["status"] == "pass", result["findings"]


def test_fenced_code_is_masked() -> None:
    text = "正常的一句話。\n\n```python\n# 本質上 賦能 leverage\n```\n"
    assert rules(text) == set()
    assert "essence_claim" in {f["rule"] for f in audit.audit_text(text, mask=False)["findings"]}


def test_inline_code_and_urls_are_masked() -> None:
    text = "設定 `empower_mode` 後到 https://example.com/leverage 看結果。"
    assert rules(text) == set()


def test_ignore_region_is_masked_and_line_numbers_survive() -> None:
    text = (
        "第一行沒問題。\n"
        "<!-- im-human: off -->\n"
        "範例：本質上、賦能、打造。\n"
        "<!-- im-human: on -->\n"
        "本質上這行要被抓。\n"
    )
    findings = audit.audit_text(text)["findings"]
    assert [f["line"] for f in findings if f["rule"] == "essence_claim"] == [5]


def test_line_numbers_are_correct() -> None:
    text = "第一行。\n第二行。\n本質上第三行。\n"
    finding = next(f for f in audit.audit_text(text)["findings"] if f["rule"] == "essence_claim")
    assert finding["line"] == 3


def test_ending_engagement_question() -> None:
    assert "ending_engagement_question" in rules("今天講完了。\n\n你覺得呢？")


def run_cli(*args: str, stdin: str | None = None) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, str(SCRIPT), *args],
        input=stdin,
        capture_output=True,
        text=True,
        encoding="utf-8",
    )


def test_cli_stdin_json_and_exit_codes() -> None:
    proc = run_cli("--json", "--fail-on-review", "-", stdin="這是一個很好的問題。\n")
    assert proc.returncode == 1
    data = json.loads(proc.stdout)
    assert data["<stdin>"]["blocker_count"] >= 1

    proc = run_cli("--fail-on-review", "-", stdin="建置從八分鐘降到兩分鐘。\n")
    assert proc.returncode == 0, proc.stdout


def test_cli_directory_recursion(tmp_path: Path) -> None:
    (tmp_path / "a.md").write_text("本質上這是問題。\n", encoding="utf-8")
    (tmp_path / "sub").mkdir()
    (tmp_path / "sub" / "b.txt").write_text("正常句子。\n", encoding="utf-8")
    (tmp_path / "skip.py").write_text("本質上 = 1\n", encoding="utf-8")
    proc = run_cli("--json", str(tmp_path))
    data = json.loads(proc.stdout)
    assert sorted(Path(k).name for k in data) == ["a.md", "b.txt"]


def test_version_flag() -> None:
    proc = run_cli("--version")
    assert audit.__version__ in proc.stdout
