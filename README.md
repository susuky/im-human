# im-human｜去 AI 味與防禦式寫作

讓 Codex、Claude 等 AI 助理少寫防禦式解釋，把回答、教材與技術文件寫成人話。支援台灣繁體中文與英文。

處理句句先免責、影片筆記只報秒數、客服客套話蓋過解法等問題。改寫保留原文的事實、數字、適用條件與立場；教材則直接講原理、操作與判斷標準。

[English](README.en.md) · [技能規則](SKILL.md) · [MIT License](LICENSE)

## 先試一段

在網頁聊天中，附上 [SKILL.md](SKILL.md)，再貼上這段要求與你的草稿：

```text
請依 im-human 的編輯模式改寫下文，使用台灣繁體中文。
保留原文的事實、數字、條件與立場，刪除客套與預防性解釋。

［貼上草稿］
```

想用在日常中文對話，可將[短版自訂指令](prompts/chatgpt-custom-instructions.md)的程式碼區塊貼入自訂指令欄位；[完整專案指令](prompts/chatgpt-project.md)另含教材與文件規則。

## 改寫前後

以下是手寫合成示例。每組的數據、操作與承諾都已包含在原稿中。

### 日常回答：拿掉套話，留下做法

**改寫前**

> 在當今遠距工作日益普及的時代，非同步溝通已成為團隊不可或缺的核心能力。我們團隊規定，能用三段文字講清楚的事就不開會，改貼到 Notion，讓大家在 24 小時內回覆。首先，這有助於建立清楚的文件規範；其次，能減少同步會議；最後，實行兩個月後，每週會議時間減半。說到底，遠距工作是一場關於自律與信任的修行。

**改寫後**

> 我們團隊把能用三段文字講清楚的事貼到 Notion，讓大家在 24 小時內回覆，省下開會的時間。這項規定實行兩個月後，每週會議時間減半。

### 工程文件：交代成果與下一步

**改寫前**

> 值得注意的是，將快取切換至 Redis 只回答了讀取延遲的問題，首頁查詢的 P99 延遲從 820ms 降到 95ms，並沒有解決秒殺活動大量寫入時的資料庫鎖死。讀取快取與寫入佇列是兩個不同的機制，不能混為一談。我們已排定下週接上 Kafka 佇列緩衝寫入。這次調整不僅提升了系統韌性，更為後續的高併發架構奠定了基礎。

**改寫後**

> 把快取換成 Redis 之後，首頁查詢的 P99 延遲從 820ms 降到 95ms。秒殺活動大量寫入時，資料庫仍會鎖死；下週要接上 Kafka 佇列來緩衝寫入。

### 影片教材：把畫面筆錄寫成操作說明

**改寫前**

> 在 01:45 處，畫面左側紅框標出了「匯出」按鈕，示範者進行了按鈕的點擊。01:50 處，畫面切換到匯出設定視窗，綠圈標示的位置是 CSV 選項。講師說，要用 Excel 開檔時，應選擇 UTF-8 with BOM 編碼，再按「下載」。來源連結位於本課附錄。

**改寫後**

> 按「匯出」，選擇 CSV。要用 Excel 開檔時，編碼選 UTF-8 with BOM，再按「下載」。
>
> 來源片段：01:45–01:50，連結見本課附錄。

更多場景見[繁中範例](references/tw/examples.md)與[雙語範例](references/bilingual/examples.md)。

## 安裝

### 選擇技能目錄

以下命令需要 Git，預設安裝到 Codex 的個人技能目錄。使用其他工具時，將 `skillsDir` 或 `skills_dir` 改成表中的位置。

| 工具 | 個人技能目錄 | 專案內技能目錄 |
| --- | --- | --- |
| [Codex](https://learn.chatgpt.com/docs/build-skills#where-codex-loads-local-skills) | `~/.agents/skills` | `.agents/skills` |
| [Claude Code](https://code.claude.com/docs/en/skills#choose-where-skills-load) | `~/.claude/skills` | `.claude/skills` |
| [Gemini CLI](https://geminicli.com/docs/cli/skills/) | `~/.gemini/skills` | `.gemini/skills` |
| [Antigravity](https://antigravity.google/docs/skills) | `~/.gemini/config/skills` | `.agents/skills` |

`~` 代表使用者家目錄。例如安裝 Claude Code，PowerShell 第一行改成 `$skillsDir = Join-Path $HOME '.claude/skills'`，Shell 第一行改成 `skills_dir="$HOME/.claude/skills"`。

專案安裝請在專案根目錄執行，改設 `$skillsDir = '.claude/skills'` 或 `skills_dir=".claude/skills"`；其他工具依表格替換路徑。

### Windows（PowerShell）

```powershell
$skillsDir = Join-Path $HOME '.agents/skills'
New-Item -ItemType Directory -Path $skillsDir -Force | Out-Null
git clone https://github.com/susuky/im-human.git (Join-Path $skillsDir 'im-human')
```

### macOS／Linux／WSL（Shell）

```sh
skills_dir="$HOME/.agents/skills"
mkdir -p "$skills_dir"
git clone https://github.com/susuky/im-human.git "$skills_dir/im-human"
```

安裝後，在工具的技能清單中選擇 `im-human`；若尚未出現，重新啟動工具。

### 更新與手動安裝

以 Git 安裝的版本，在該技能資料夾內執行：

```sh
git pull --ff-only
```

手動安裝可[下載 ZIP](https://github.com/susuky/im-human/archive/refs/heads/main.zip)，解壓縮後把整個資料夾命名為 `im-human`，放進選好的技能目錄。更新手動安裝時，以新版檔案替換同一資料夾；自行修改過的規則先另存。沿用舊版 `~/.codex/skills/im-human` 的使用者，也在原位置更新。

## 使用方式

| 任務 | 模式 | 做什麼 |
| --- | --- | --- |
| 日常問答、討論方案、解釋程式碼 | 語態（Voice） | 結論先行，刪除客套、套話與預防性解釋 |
| 編輯現成草稿 | 編輯（Edit） | 保留事實與立場，調整用字、句型及段落 |
| 整理影片、逐字稿、程式碼或規格 | 教材與文件（Authoring） | 組織原理、步驟與判準，保留來源與必要條件 |

Codex 可用 `$im-human` 呼叫；Claude Code 使用 `/im-human`。例如：

```text
$im-human 把下面這段改自然，保留數字、技術條件與作者立場。

$im-human 先指出這份文件哪裡像 AI，最多列五項，先不要改全文。

$im-human 把逐字稿整理成圖文教材，講清楚操作步驟與判斷標準。
```

長文可指定「保留篇幅」或「一句都別刪」，依[長文編修規則](references/bilingual/operation-manual.md)處理。

## 批次檢查文件

[audit_ai_flavor.py](scripts/audit_ai_flavor.py) 用詞彙、正則與結構密度找出需要複核的段落，提供行號和原文片段。它使用 Python 3 標準庫，支援檔案、資料夾與萬用字元。

在已安裝的 `im-human` 資料夾內執行；macOS／Linux 可將 `python` 改為 `python3`：

```sh
python scripts/audit_ai_flavor.py README.md README.en.md
python scripts/audit_ai_flavor.py "path/to/notes/*.md" --json
python scripts/audit_ai_flavor.py path/to/draft.md --fail-on-review
```

`--fail-on-review` 在文件需要複核時回傳 1，通過時回傳 0；路徑不存在或沒有可掃描檔案時回傳 2。命中引用、術語或討論寫作規則的內容時，按語境複核。

## 規則與範例

| 檔案 | 內容 |
| --- | --- |
| [SKILL.md](SKILL.md) | 三種模式、保真規則、寫作範例與自檢 |
| [繁中規則](references/tw/patterns.md) | 45 種寫作痕跡與判斷邊界 |
| [台灣用語](references/tw/taiwan-localization.md) | 用語、標點及工程慣用詞 |
| [寫作場景](references/tw/scenes.md) | 教材、PR、社群、商務與客服 |
| [結構規則](references/bilingual/structures.md) | 句型密度與必要對比的保留條件 |
| [保護清單](references/tw/protected-list.md) | 數字、引文、技術片段與作者立場 |
| [英文寫作](references/bilingual/positive-style.md) | 自然英文、段落節奏與具體表達 |

維護者可在 repo 根目錄執行現有檢查：

```sh
python -m unittest discover -s scripts -p "test_*.py"
```

## 授權

[MIT](LICENSE) · Copyright (c) 2026 susuky
