# SEO / GEO 最佳實踐

## GitHub Repository Description（≤ 160 字元）

這是 Google 搜尋結果裡顯示的摘要，也是 AI（ChatGPT/Perplexity/Gemini）引用專案時的描述來源。

**格式範本：**
```
[動詞短語：功能描述] — [技術關鍵字1], [技術關鍵字2]. [可選：一個差異化說明]
```

**範例（好）：**
```
Generate beautifully typeset travel guidebook PDFs with parallel AI research agents and Playwright export
AI agent skill for creating professional travel itinerary books from natural language trip descriptions
```

**範例（差）：**
```
🚀 Amazing travel tool that makes your trips AWESOME!!
一個很強大的旅行工具
```

規則：
1. 英文優先（國際受眾更廣）
2. 動詞開頭（Generate/Build/Create/Convert/Automate）
3. 包含核心技術名詞（作為 SEO 關鍵字）
4. 不用 emoji，不用驚嘆號，不說「very good」「amazing」
5. 描述「做什麼」而不是「有多好」

---

## GitHub Topics（7-10 個）

Topics 直接影響 GitHub 搜尋排名和 Explore 推薦。

**分類策略：**

| 類別 | 數量 | 範例 |
|------|------|------|
| 技術棧 | 2-3 | `nodejs`, `python`, `typescript` |
| 框架/工具 | 2-3 | `playwright`, `claude`, `react` |
| 應用領域 | 2-3 | `travel`, `pdf-generation`, `automation` |
| 專案類型 | 1-2 | `agent-skill`, `cli-tool`, `library` |

**避免：**
- 太寬泛：`software`, `tool`, `project`, `github`
- 重複資訊：如果 description 裡有 `nodejs`，topics 裡可以省略
- 超過 10 個：品質比數量重要

---

## README H1 標題 SEO

H1 是爬蟲權重最高的訊號。

```markdown
# Travel Guidebook
```

規則：
- 必須是專案的正式名稱（和倉庫名一致或接近）
- 不在 H1 裡塞關鍵字（Google 會降權）
- H1 之後的 blockquote 或 **bold** 標語可以包含自然關鍵字

---

## GEO（生成式引擎優化）

AI 搜尋引擎（ChatGPT/Perplexity/Claude）引用 README 時，優先選擇：

1. **結構清晰**：有明確的 H2 章節標題
2. **數據具體**：有具體數字（「5 分鐘內生成」「支援 30+ 頁」）
3. **程式碼範例**：有可執行的命令範例
4. **對比說明**：說明與其他方案的區別（「不是樣板填充，而是...」）

在 README 開頭的「這是什麼」章節，用 1-2 句話精確描述專案，這段話很可能被 AI 直接引用。
