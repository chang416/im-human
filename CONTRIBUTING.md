# 參與貢獻

歡迎開 issue 或 PR。這個專案很小，下面這些就是全部規則。

## 最有用的回報

1. **掃描器誤殺或漏抓**：用「掃描器誤判」範本，附上原句和你預期的結果。這類回報最好重現，也最快能修。
2. **語態模式講錯話**：貼出 AI 的原始輸出、你用的平台（Claude Code、claude.ai、Codex、ChatGPT）和模型。
3. **台灣用語對照有錯或缺**：直接發 PR 改 `references/tw/taiwan-localization.md`。

## 開發

```bash
git clone https://github.com/chang416/im-human.git
cd im-human
python -m pip install pytest
python -m pytest -q
```

掃描器是單一檔案、只用標準函式庫，請維持這樣。

- 新增規則時，在 `tests/test_audit.py` 的 `test_rule_fires` 補至少一個會命中的句子，並確認 `test_plain_text_passes` 裡的正常句子沒有被誤殺。
- 詞表繁簡兩形都要收。
- 改 `SKILL.md` 的行為合約時，`prompts/` 底下兩份 ChatGPT 貼上版也要同步。
- 文件本身也要過掃描器：`python scripts/audit_ai_flavor.py CONTRIBUTING.md`。

## 發版

1. 更新 `CHANGELOG.md` 和 `scripts/audit_ai_flavor.py` 的 `__version__`。
2. 打 tag：`git tag v1.2.3 && git push --tags`。
3. Release workflow 會跑測試、打包 `im-human.zip` 並建立 GitHub release。
4. 同步移動大版本 tag，讓 `uses: chang416/im-human@v1` 拿到新版：`git tag -f v1 && git push -f origin v1`。

## 範圍

只做台灣繁體中文和英文。簡體中文、翻譯、規避 AI 偵測器的需求不會收。

## 自動審查

開 PR 之後，CI 會跑測試；維護者設定好 `OPENAI_API_KEY` 時，[Codex](https://github.com/openai/codex-action) 也會依照 `AGENTS.md` 的規則先做一輪審查，結果留在 PR 留言。它只是第一道檢查，最後由維護者決定。
