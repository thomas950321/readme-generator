# GitHub 元資訊建議規範

Repository Description 和 Topics 是 GitHub 搜尋、Trending 關聯與 AI 搜尋引用的入口。它們不寫入 `README.md`，只在最終回覆裡作為獨立建議輸出。

---

## First-Principles 目標

- **Description** 回答：這個專案為誰創造什麼結果。
- **Topics** 回答：這個專案應該被放進哪些搜尋桶。
- **推薦數量**：高品質 7–9 個通常優於鋪滿 20 個。
- **Trending / SEO / GEO 平衡**：涵蓋熱門搜尋詞，同時忠於專案事實，方便 AI 引用。

---

## Description 生成規則

生成 3 個候選並逐個打分：

```text
[Verb] [specific outcome] for [audience] — [1-3 precise keywords]
```

### 硬約束

- 英文優先，≤ 160 字元。
- 動詞開頭：`Design` / `Generate` / `Build` / `Create` / `Convert` / `Automate`。
- 包含專案最核心的 2–3 個關鍵字。
- 不用 Emoji、驚嘆號、行銷形容詞。
- 不寫無法從專案事實支撐的能力。

### 評分與星級

| 維度 | 分值 | 判斷 |
|------|------|------|
| 準確性 | 40 | 是否忠於專案真實能力 |
| 搜尋價值 | 25 | 是否涵蓋 GitHub / Google 常搜尋詞 |
| AI 可引用性 | 20 | 是否能被 ChatGPT / Claude / Perplexity 直接理解 |
| 克制程度 | 15 | 是否沒有誇張和廢話 |

| 分數 | 星級 |
|------|------|
| 90–100 | 5 星，推薦使用 |
| 80–89 | 4 星，可用但可再精簡 |
| 70–79 | 3 星，只適合備選 |
| < 70 | 不推薦 |

---

## Topics 生成規則

### 候選來源

- 專案類型：`agent-skill`, `cli-tool`, `developer-tools`, `documentation`
- 應用領域：`readme`, `github-readme`, `open-source`, `portfolio`
- 當前趨勢：AI agent、developer tooling、documentation automation
- 專案實際檔案與 README 敘事中出現的關鍵字

### 篩選規則

- 推薦 7–9 個，不超過 10 個（跨多領域專案除外）。
- Topic 必須小寫，只用字母、數字與 hyphen。
- 刪除太泛的詞：`software`, `tool`, `app`, `github`, `project`, `ai`。
- 刪除重複詞：`open-source` 和 `opensource` 只留一個。
- 不為追熱門添加不真實的 topic。

### 輸出格式

```text
GitHub Description 推薦：

1. ★★★★★ <description>
   理由：...

2. ★★★★☆ <description>
   理由：...

最終推薦：<description>

GitHub Topics 推薦：

加入：
- ★★★★★ github-readme — 精準描述專案用途
- ★★★★★ agent-skill — 符合專案形態

不建議加入：
- ★★☆☆☆ ai — 太泛，搜尋噪音大
- ★★☆☆☆ github — 太泛，不能幫助分類
```

---

## 選用 `gh` CLI 更新

`git` 命令不能修改 GitHub 儲存庫的 Description 或 Topics（它們屬於平台元資訊）。若使用者已安裝 `gh`、當前目錄為 Git 倉庫且能解析 GitHub remote，可建議使用 `gh repo edit` 更新；**不要擅自執行**，必須先列出命令並等待使用者確認。

```bash
# 檢查環境
gh --version
git remote -v

# 檢視現有元資訊
gh repo view OWNER/REPO --json description,repositoryTopics

# 更新元資訊
gh repo edit OWNER/REPO \
  --description "<final-description>" \
  --add-topic topic-one \
  --add-topic topic-two
```

若沒有 `gh`，只給出推薦值讓使用者至 GitHub 頁面手動更新。
