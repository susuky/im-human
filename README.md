# im-human｜台灣繁體中文與英文「說人話」與反防禦寫作技能

[![規則主合約: SKILL.md](https://img.shields.io/badge/SKILL.md-%E8%A6%8F%E5%89%87%E4%B8%BB%E5%90%88%E7%B4%84-blue.svg?style=flat-square)](SKILL.md)
[![MIT License](https://img.shields.io/badge/License-MIT-green.svg?style=flat-square)](LICENSE)
[![支援工具](https://img.shields.io/badge/Agents-Codex%20%7C%20Claude%20Code%20%7C%20Gemini%20CLI%20%7C%20Antigravity-111827.svg?style=flat-square)](#一鍵安裝指南)
[![自動檢查](https://img.shields.io/badge/Audit-Python%203%20Stdlib-blueviolet.svg?style=flat-square)](#自動掃描腳本audit_ai_flavorpy)

**繁體中文** · [English](README.en.md) · [技能合約](SKILL.md) · [自訂指令短版](prompts/chatgpt-custom-instructions.md) · [MIT License](LICENSE)

---

受夠了 AI 動不動就寫「在當今瞬息萬變的時代、首先其次最後、不是 A 而是 B」的行銷套話？
更煩人的是，當你叫 **Codex、GPT、Claude** 寫技術文件、整理課程筆記或修改論文時，它們為了「怕講錯話被抓包」，會自動切換成**防禦性解釋模式**：

1. **封殺第一代「浮誇行銷小編與客服套話」**：砍掉空泛拔高（「賦能」「閉環」「底層邏輯」「全方位」）、切吐司路標詞（「首先／其次／最後」）、假頓悟二元對比與馬克杯金句收尾。
2. **根除第二代推論／代理模型（Codex、o3、GPT、Claude）的「法醫驗屍報告＋監視器報時筆錄＋防禦免責『不字訣』連發」**：徹底拔除「這只回答了 A 沒有解決 B」「只能說明」「不足以證明」「不等同於」「不能僅憑」「尚不能視為」（多到被社群做成 OpenAI Logo 梗圖），以及「在 02:14 處綠圈標出受試者、將 X 與 Y 分開記錄作為比較基準」的冰冷筆錄。
3. **封殺學術論文、研究計畫與技術報告的「給審稿人遞刀子式防禦寫作」**：徹底清除審稿人還沒開口，AI 就先幫你寫滿的「遺憾的是」「效果有限」「仍明顯落後」「我們並不聲稱」「僅做了初步嘗試」——**避免提前把刀子遞到審稿人手裡，還附贈一份使用說明。**

`im-human` 結合**台灣資深同事／領域教練的實話語感**、**學術發布會原則（The Press-Release Principle）**與**主動斷言與正向範圍界定（Calibrated Assertiveness & Positive Scope）**，讓任何模型把結論、優勢、操作判準與研究邊界一次講清楚，同時嚴守原文事實與學術誠信。

---

## 30 秒免安裝體驗（Copy-and-Go）

在網頁版 ChatGPT、Claude 或 Gemini 中，直接附上 [SKILL.md](SKILL.md)，再貼上這段指令和你的草稿：

```text
請依 im-human 的編輯模式改寫下文，使用台灣繁體中文。
保留原文的所有事實、數據、專名、必要條件與作者立場。
徹底刪除客套廢話、防禦性免責說教、「不字訣」切割、監視器看圖報時與自我削弱謙辭；
論文與報告請依發布會原則改為觀點前置、正向範圍界定與客觀指標權衡。

［貼上你的草稿］
```

如果想讓日常對話從第一句就說人話，直接複製[短版自訂指令](prompts/chatgpt-custom-instructions.md)（1,432 字，符合 ChatGPT Custom Instructions 上限）；團隊或 Coding Agent 可直接把[完整專案指令](prompts/chatgpt-project.md)貼進 ChatGPT Projects、Claude Project 或 `AGENTS.md`／`CLAUDE.md`。

---

## 核心對比矩陣：傳統 AI 防禦／套話草稿 vs. `im-human` 重構

| 寫作病灶 | 傳統 AI 防禦／套話草稿（❌） | `im-human` 重構寫法（✅） | 關鍵機制 |
|---|---|---|---|
| **推論模型「不字訣」免責切割** | ❌ 「壓測延遲下降只能說明目前樣本讀取變快了，不足以證明架構穩定，也不等同於寫入瓶頸已解決，我們不能僅憑單次數據就斷定沒問題。」 | ✅ 「壓測的讀取延遲降到 95ms，寫入還沒測過。明天下班前把秒殺流量的寫入壓測跑完，確認過關就能上線。」 | 拔除連環防禦退路，證據到哪結論到哪，直接給下一步。 |
| **教學影片「監視器看圖報時」** | ❌ 「提交組的負重參數未另報。在 02:52 處綠圈標出示範者上胸，單靠改變手部位置並不能保證胸廓展開，應將起始角度分開記錄作為基準。」 | ✅ 「助教輕點學員的上胸與鎖骨下方，提示『吸氣時胸骨先往前上方送，雙手只是順著張力跟上去』。」 | 刪掉像素報時與病歷表抽離詞，轉譯成讀者可做的判準。 |
| **論文引言「前置道歉與消極排除」** | ❌ 「雖然解決平台治理爭端顯然超出了這項初步探索的範圍，但我們並不聲稱本樣本能代表所有城市治理情境，只能提供非常有限的參考。」 | ✅ 「演算法內容治理顯著重塑了線上社群的參與生態。本文分析 2015 至 2023 年三種制度環境下的城市治理案例。」 | 觀點直接破題，把消極排除轉為正向範圍界定。 |
| **實驗指標「自我削弱說輸」** | ❌ 「遺憾的是，該模型準確率較低（89% 對比基線的 90%），顯示本方法仍存在明顯局限與很大提升空間。」 | ✅ 「該方法將推論延遲從 100ms 降至 60ms，準確率維持在 89%（基線為 90%）。」 | 不占優結果不說輸，客觀呈現在 Pareto 前沿上的權衡。 |
| **研究過程「試錯流水帳」** | ❌ 「我們先嘗試了方案 A，接著測試了方案 B 但效能不彰，最後選擇並實作了方案 C。」 | ✅ 「問題 X 影響跨節點排程效率，既有方法缺乏動態緩衝，本文提出方案 C，三個基準測試顯示延遲下降 38%。」 | 發布會原則：不寫實驗日記，只留最終成立的論證主線。 |
| **客服商務「頒獎開場＋四層墊詞」** | ❌ 「感謝您的寶貴回饋！關於匯出亂碼問題，可能潛在地與預設編碼格式在某種程度上有所關聯，希望這對您有幫助！」 | ✅ 「報表用 Excel 打開會亂碼，是因為舊版預設輸出無 BOM 的 UTF-8。我們剛更新上線，現在匯出 CSV 會自動帶入 BOM 標記。」 | 第一句直接給原因與解法，不演情緒潤滑劑。 |

---

## 四大實戰場景改寫前後對照（Before vs. After）

一般去 AI 味指令只叫模型「不要像 AI、不要亂編」，結果推論模型會走向另一個極端：句句防禦、只報畫面像素與秒數、寫論文未戰先跪。下面四組對照直接看出差別：

### 案例 1：整理教學影片與圖文文章（拔除「監視器報時腔＋病歷表腔＋記帳腔」）

* ❌ **一般推論模型寫出來的災難（驗屍報告＋看圖報時）**：
  > 提交組的負重參數未另報。在 02:52–02:58 處，指導者在上胸與肩前附近接受接觸提示；03:00–03:14 接觸放開後，這位練習者指向自己的胸前。單靠改變手部位置並不能保證胸廓展開，練習時應將起始角度與主觀費力程度分開記錄，作為後續回測的比較基準。
* ✅ **掛載 `im-human` 後的人話（專業教練口吻）**：
  > 站姿拉彈力帶上舉時，很多人會不自覺用肩膀前側硬拉，胸骨根本沒動。助教直接輕點學員的上胸與鎖骨下方，提示「吸氣時胸骨先往前上方送，雙手只是順著張力跟上去」。放手後學員再推一次，馬上能指著胸口確認自己抓到由胸骨帶動雙臂的發力感。

### 案例 2：軟體架構與工程溝通（拔除「防禦免責說教＋進行體官腔＋拔高殼」）

* ❌ **一般模型寫出來的災難（防禦切割＋進行體官腔）**：
  > 值得注意的是，將快取層切換至 Redis 只回答了讀取延遲的問題，並沒有解決資料庫寫入鎖死。讀取快取與寫入佇列是兩個不同的機制，不能混為一談。在本次重構中，系統進行了快取策略的優化，這不僅提升了系統韌性，更為後續的高併發架構奠定了堅實的基礎。
* ✅ **掛載 `im-human` 後的人話（台灣資深工程師口吻）**：
  > 把快取換成 Redis 之後，首頁查詢的 P99 延遲從 820ms 降到 95ms。不過這一步只會減輕讀取壓力；遇到秒殺活動那種瞬間大量寫入，資料庫還是會鎖死，那部分下週要另外接 Kafka 佇列來緩衝。

### 案例 3：學術論文、研究計畫與技術報告（拔除「給審稿人遞刀子＋消極免責＋自我削弱」）

* ❌ **一般模型寫出來的災難（未戰先跪＋消極免責＋說輸）**：
  > 首先需要強調的是，我們並不聲稱本架構在所有基準上皆優於既有模型，也未能完全解決長序列推論的記憶體問題。受限於算力，本文僅在較小基線上做了初步嘗試，只能提供有限參考。遺憾的是，SparseBlock 在 32k 基準的準確率為 89%（基線為 90%），顯示本方法效果有限、仍有很大提升空間。
* ✅ **掛載 `im-human` 後的人話（發布會原則＋正向界定＋Pareto 權衡）**：
  > 本文提出 SparseBlock 區塊稀疏注意力機制，解決長序列推論的記憶體瓶頸。在 32k token 標準基準測試中，SparseBlock 將推論延遲從 100ms 降至 60ms、峰值 VRAM 消耗減少 42%，準確率維持在 89%（基線為 90%）。本實驗評估 4k 至 64k 序列長度；70B 以上參數規模的跨節點擴展性留待後續分散式測試評估。

### 案例 4：產品公告與客服回覆（拔除「頒獎開場＋四層避險墊詞」）

* ❌ **一般模型寫出來的災難**：
  > 感謝您的寶貴回饋！這真是一個非常棒的觀察。關於您提到的匯出報表亂碼問題，可能潛在地與預設編碼格式在某種程度上有所關聯。為了給您帶來更流暢、更穩定、更高效的體驗，我們已進行了匯出模組的調整，希望這對您有幫助！
* ✅ **掛載 `im-human` 後的人話**：
  > 報表用 Excel 打開會亂碼，是因為舊版預設輸出無 BOM 的 UTF-8。我們剛更新上線，現在匯出 CSV 會自動帶入 BOM 標記，直接雙擊打開就是正常中文字了。請重新匯出試試；如果手邊的舊檔急需轉檔，直接回信傳給我處理。

---

## 一鍵安裝指南

### 技能目錄對照表

下列 Git 安裝指令預設放進 Codex 個人技能目錄；若使用其他工具，將 `$skillsDir` 或 `skills_dir` 換成對應路徑即可：

| 工具 | 個人技能目錄 | 專案內技能目錄 |
| --- | --- | --- |
| [Codex](https://learn.chatgpt.com/docs/build-skills#where-codex-loads-local-skills) | `~/.agents/skills` | `.agents/skills` |
| [Claude Code](https://code.claude.com/docs/en/skills#choose-where-skills-load) | `~/.claude/skills` | `.claude/skills` |
| [Gemini CLI](https://geminicli.com/docs/cli/skills/) | `~/.gemini/skills` | `.gemini/skills` |
| [Antigravity](https://antigravity.google/docs/skills) | `~/.gemini/config/skills` | `.agents/skills` |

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

如果是從本機下載的倉庫資料夾複製安裝（以 Windows PowerShell 為例）：

```powershell
$target = Join-Path $HOME '.agents/skills/im-human'
New-Item -ItemType Directory -Path $target -Force | Out-Null
Copy-Item -LiteralPath 'SKILL.md', 'README.md', 'README.en.md', 'LICENSE', 'references', 'prompts', 'scripts' -Destination $target -Recurse -Force
```

安裝完成後在工具的技能清單選取 `im-human`；若還沒出現，重啟一次工具。以 Git 安裝的版本要更新時，進技能資料夾執行 `git pull --ff-only`。不想用 Git 也可直接[下載 ZIP](https://github.com/susuky/im-human/archive/refs/heads/main.zip)，解壓後將資料夾改名為 `im-human` 放進技能目錄；沿用舊路徑 `~/.codex/skills/im-human` 的使用者直接在原位置更新。

---

## 三種運作模式 × 5 階段反防禦重寫管線

你不需要背複雜參數，直接講要做什麼，模型就會切換對應模式：

| 你要做的事 | 觸發模式 | 運作原則 |
| --- | --- | --- |
| **日常問答、寫 code 解釋、討論方案** | **1. 語態模式（Voice）** | 第一句直接講結論與原因，長短句交錯，零客套開場、零免責結尾。 |
| **幫現成草稿順稿、論文／計畫反防禦改寫** | **2. 編輯模式（Edit）** | 嚴守原文數據、專名與作者立場；支援「先看哪裡像 AI」的診斷標註（Annotation）與長文保長度（Bounded / In-place）。 |
| **從影片、逐字稿、論文、程式碼產出文章與文件** | **3. 文章與文件產出模式（Authoring）** | 轉化為「沒看過原片／原檔的人也能看懂」的教學或發布會式論證文件，交代原理、步驟與判準。 |

改寫論文、研究計畫、Rebuttal 或技術報告時，依循 5 階段管線處理每一段防禦表述：

```text
1. 功能診斷 ──▶ 區分「無用免責」「必要範圍條件」「真實方法局限」
2. 免責修剪 ──▶ 刪除未問先答的辯解、儀式化自貶與「不字訣」退路
3. 正向投射 ──▶ 把「並不聲稱／無意提供」改寫為明確的時空、資料與參數邊界
4. 校準權衡 ──▶ 壓縮層疊對沖、錨定觀測條件；取捨指標寫成客觀 Pareto 權衡，不說輸
5. 結構解耦 ──▶ 摘要／引言／結論強化主線與記憶點，真實限制歸位至方法或限制專節
```

**常用呼叫方式（Codex 用 `$im-human`，Claude Code 用 `/im-human`）：**

```text
$im-human 接下來用台灣繁體中文回答，直接講重點，不要寫免責聲明或客套話。

$im-human 依編輯模式改寫這段文字，保留數據與條件，拔除「不字訣」防禦與套話：
［貼上草稿］

$im-human 依發布會原則與正向範圍界定改寫這段論文引言與實驗討論，不給審稿人遞刀子，不捏造數據：
［貼上論文段落］

$im-human 讀取這份逐字稿與影格，整理成給學員複習的圖文文章，講動作原理與判斷標準，不寫監視器報時筆錄。
```

---

## 自動掃描腳本（`audit_ai_flavor.py`）

改完稿或批次產出文章後，可用內建 Python 腳本（零外部依賴，僅需 Python 3 標準庫）做機械回歸檢查，抓出「行銷小編詞、驗屍報告腔、防禦說教『不字訣』詞簇、中英文學術免責腔、看圖報時腔、中國大陸用語、句型模具連發」：

```sh
# 掃描單檔、多檔、資料夾或萬用字元（UTF-8）
python scripts/audit_ai_flavor.py README.md README.en.md
python scripts/audit_ai_flavor.py "path/to/notes/*.md" --json
python scripts/audit_ai_flavor.py path/to/lessons --json

# 用於 CI 或自動化驗收：需複核時回傳 1，通過回傳 0，路徑錯誤回傳 2
python scripts/audit_ai_flavor.py path/to/draft.md --fail-on-review
```

資料夾會遞迴掃描 Markdown、純文字、JSON 與 HTML（含 `.html`、`.htm`）。HTML 會讀取正文、表單與圖片等文字標籤，以及內嵌的 JSON 教材資料，命中處標示原始檔案行號；CSS、一般 JavaScript 程式碼及程式範例會略過。外部腳本生成的文字請另掃來源檔案。

> **判讀提示**：腳本抓的是高風險句型與詞彙。若命中處屬於「引用原話、討論禁詞本身、或必要專有名詞」，依語境人工確認即可放行。維護者可執行 `python -m unittest discover -s scripts -p "test_*.py"` 跑完所有單元與整合測試。

---

## 檔案結構與參考武器庫

| 檔案路徑 | 內容說明 |
| --- | --- |
| [`SKILL.md`](SKILL.md) | 技能主合約：三種模式、病灶 A/B 總表、發布會原則、跨領域 Before/After 與 15 秒自檢。 |
| [`references/tw/patterns.md`](references/tw/patterns.md) | **核心武器庫**：台灣繁中 45 種 AI 寫作病灶（含不字訣詞雲、學術遞刀子腔、驗屍報告腔、看圖報時腔、記帳腔）與誤殺邊界。 |
| [`references/tw/scenes.md`](references/tw/scenes.md) | 八大情境策略：教學講義、工程 PR、**學術論文／計畫／Rebuttal（含 5 階段管線與 SOP 規範）**、社群、電子報、銷售、客服、辦公。 |
| [`references/tw/examples.md`](references/tw/examples.md) | 八大場景完整 Before/After 改寫示範與診斷標註（Annotation）示範。 |
| [`references/tw/taiwan-localization.md`](references/tw/taiwan-localization.md) | 台灣日常與工程慣用詞彙對照表與全形標點規範。 |
| [`references/tw/humanize.md`](references/tw/humanize.md) | 如何擺脫「每句都正確、整篇卻像規格書」的溫吞感，寫出節奏與判斷力。 |
| [`references/tw/protected-list.md`](references/tw/protected-list.md) | 五類保護對象、誤殺防護表與回讀核對程序。 |
| [`references/bilingual/operation-manual.md`](references/bilingual/operation-manual.md) | 長文編修（`bounded`／`in-place`／二次審稿）與雙語細則，搭配 [`structures.md`](references/bilingual/structures.md)、[`severity.md`](references/bilingual/severity.md)、[`scene-packs.md`](references/bilingual/scene-packs.md)、[`phrases-en.md`](references/bilingual/phrases-en.md) 與 [`examples.md`](references/bilingual/examples.md)。 |
| [`prompts/`](prompts/) | ChatGPT Custom Instructions（1,432 字短版）與 ChatGPT Project／Claude／Codex `AGENTS.md` 完整指令模板。 |
| [`scripts/audit_ai_flavor.py`](scripts/audit_ai_flavor.py) | 繁中／英文 AI 痕跡、不字訣詞簇、學術防禦免責、簡體殘留與標點掃描腳本。 |

## 授權

[MIT License](LICENSE) · Copyright (c) 2026 susuky
