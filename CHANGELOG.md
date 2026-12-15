# Changelog

格式參考 [Keep a Changelog](https://keepachangelog.com/zh-TW/1.1.0/)，版本號照 [SemVer](https://semver.org/lang/zh-TW/)。

## [1.0.0] - 2026-12-15

第一個正式版。技能本體的行為合約沒有改，這版主要補掃描器的漏洞和發行流程。

### Added
- 掃描器新增「AI 開場白／客套收尾」規則：`這是一個很好的問題`、行首的 `當然！`、`如果你還有其他問題`、`歡迎隨時提問`，英文層補上行首 `Certainly!` / `Absolutely!` 與 `feel free to ask`。這些在 SKILL.md 裡早就禁了，但掃描器一直沒抓。
- 掃描器預設略過 fenced code、行內 code、URL，以及 `<!-- im-human: off -->` 到 `<!-- im-human: on -->` 之間的段落，跟 SKILL.md「程式碼、指令、檔名不受影響」的規則對齊。要全掃就加 `--no-mask`。
- 可以直接丟資料夾（遞迴找 `.md` `.txt` `.mdx` `.rst`），也可以用 `-` 從 stdin 讀。
- `--version`。
- GitHub Action：其他 repo 可以用 `uses: chang416/im-human@v1` 在 CI 裡掃文件。
- `scripts/package.sh`：產生 claude.ai 能直接上傳的 `im-human.zip`，release 會自動附上。
- 測試（`tests/`），CI 在 Linux / Windows / macOS × Python 3.10 / 3.13 上跑。

### Fixed
- Windows 上用 stdin 餵中文時，主控台預設用 cp950 解碼，整段變亂碼，掃描器回報「pass」。現在一律用 UTF-8 解。
- SKILL.md 指向 `references/_archive/zh-simplified/`，但那個資料夾被 `.gitignore` 排除，clone 下來根本不存在。已拿掉這個參照。

## 1.0.0 之前

2026-08-13 到 08-14 的初始提交沒有打版號，內容包括：

- 台灣繁中與英文的語態控制與去 AI 味編輯技能本體。
- 統一命名為 im-human，符合官方 skill 規格；修正 claude.ai 的 zip 打包結構。
- 掃描器補抓時代式開場與「打造」類包裝詞。
- ChatGPT 一般聊天可以直接貼的兩份 prompt，以及 27.7 秒介紹片。

[1.0.0]: https://github.com/chang416/im-human/releases/tag/v1.0.0
