---
name: readme-generator
description: >
  為 GitHub 專案生成高信噪比、作品集級的 README.md（支援單一函式庫、Monorepo 多套件、CLI/基礎設施與全端應用），並依 Diátaxis 架構規劃文件入口與 GitHub 元資訊（Description、Topics）。當使用者要求撰寫、重構或優化專案首頁與開源說明時使用；不適用於單純撰寫 API 規格書、程式註解或內部開發筆記。
  Triggers on: 幫我寫 README, 生成 README, 優化 README, 專案首頁, 開源說明, readme-generator, write readme, generate readme, optimize readme.
---

# GitHub README Generator

README 是專案的第一張作品集頁面，也是信任入口與導航樞紐，而不是完整說明書或功能清單容器。它必須在 15 秒內回答三件事：這是什麼、為什麼值得看、我怎麼開始使用。

目標是交付 **90 分以上的 README**：清楚、克制、可信，讓讀者快速做出判斷並行動。

## 第一性原理與語言規範

- **README 作為樞紐**：保持輕量與高信噪比，深層技術文件依 Diátaxis 四象限（`docs/tutorials`、`docs/how-to`、`docs/reference`、`docs/explanation`）分流。
- **漸進式揭露**：頂層放一句話定位與 3 步內快速開始；中層放架構與方案對比；底層連結至子模組、手冊與社群合約檔。
- **可信背書而非空話**：用客觀對比表、真實輸出、測試數據或架構圖說話，不寫「我們很專業」等行銷形容詞。
- **語言與純文字質感**：預設全面使用**繁體中文**（除非使用者指定其他語言）。**嚴禁使用任何 Emoji 或圖示符號**（含標題、列表、表格與按鈕），原因在於工程文件仰賴清晰的層級與節奏傳達專業感，裝飾性符號會稀釋核心技術訊號。

### 作品評分標準（低於 90 分不交付）

| 維度 | 分值 | 判斷標準 |
|------|------|----------|
| 15 秒理解 | 25 | 首頁能看懂專案名、價值、定位與適用對象 |
| 專案故事與取捨 | 20 | 講清背景痛點、核心結果與相較替代方案的客觀權衡 |
| 排版與結構 | 20 | 結構清晰、節奏分明，善用表格與架構圖，無無用堆砌 |
| 快速開始 | 15 | 安裝與使用路徑極短（≤ 3 步）、參數明確、可直接複製驗證 |
| 可信產物與生態 | 10 | 展示真實輸出、測試覆蓋、Benchmark 或清晰子模組導航 |
| 克制降噪 | 10 | 嚴格純文字無 Emoji、去掉重複口號與過度裝飾 |

---

## 執行流程

```text
Phase 0    專案閱讀與型態識別
Phase 0.5  架構圖適配性評估（可選，Mermaid）
Phase 1    專案故事與定位提煉
Phase 2    README 組裝（按型態選用模板）
Phase 3    GitHub 元資訊建議（獨立輸出，不寫入 README）
Phase 4    自動化檢查與交付
```

### Phase 0：專案閱讀與型態識別

先讀取專案再動筆，優先檢查 `README.md`、`package.json` / `pyproject.toml` / `go.mod` / `Cargo.toml`、`docs/`、主要入口與範例檔。

依專案特徵決定 README 重心：

| 專案型態 | 識別特徵 | README 核心重心 |
|----------|----------|-----------------|
| 單一函式庫 / SDK | 單一 package 檔、API 導出、輕量 CLI | 最小可重現範例、API 索引、Benchmark、相容性 |
| Monorepo 多套件 | 含 `packages/`、`apps/`、workspaces 設定 | 頂層導航樞紐、子模組矩陣、Workspace 指令與發布機制 |
| 系統服務 / CLI / 基礎設施 | Dockerfile、Compose、K8s、CLI 參數 | 前置依賴、一鍵啟動、系統架構圖、核心設定與健康檢查 |
| 全端產品 / 應用程式 | 前後端分離、UI 元件、資料庫遷移 | 核心價值、本機開發依賴、`.env` 配置與啟動流程 |

同時檢視場景與降噪原則：
- **新建 / 升級 / 重構**：升級現有 README 時保留專案獨有知識，僅重排結構並將過長的背景、設計原則或開發細節外移至 `docs/` 與標準合約檔（`CONTRIBUTING.md`、`SECURITY.md`、`CODE_OF_CONDUCT.md`、`CHANGELOG.md`）。
- **降噪審查**：勿將評分表、內部方法論、過多社交連結或泛泛的功能清單塞進 README；功能合併為 3 個結果導向能力。

### Phase 0.5：架構圖適配性評估（可選）

僅當架構圖能明顯降低理解成本時才加入（如微服務、前後端分離、複雜狀態機或資料管線）；簡單 CLI 或單一工具函式庫直接跳過，保持純文字。

若適合加入，直接使用簡潔的 **Mermaid** 語法（`flowchart LR` / `sequenceDiagram`）嵌入 `## 系統架構` 或 `## 核心架構與資料流`，無需依賴外部繪圖工具。節點文字保持簡短且不含 Emoji。

### Phase 1：專案故事與定位提煉

從程式碼與配置推斷以下 9 個欄位（僅在架構邊界或定位不明確時才詢問使用者）：
`project_name`（正式名稱）、`tagline`（一句話價值主張）、`archetype`（專案型態）、`origin`（背景痛點）、`audience`（目標受眾）、`promise`（核心結果）、`tradeoffs`（方案對比與權衡）、`proof`（真實範例或數據）、`start`（≤ 3 步的最短上手路徑）。

### Phase 2：README 組裝

請讀取 [references/templates.md](references/templates.md)，依專案型態選用「結構 A（標準專案）」或「結構 B（大型專案與 Monorepo）」，並視需要插入增強元件（Benchmark、`<details>` 折疊矩陣）。

組裝守則：
- 頂部 Badge 不超過 3–4 個，僅保留必要狀態（License、CI、Version）。
- 所有相對路徑（`./docs/...`、`./CONTRIBUTING.md`）必須指向真實存在或即將建立的檔案。

### Phase 3：GitHub 元資訊建議

Repository Description 與 Topics 屬於 GitHub 平台搜尋與 AI 引用入口，**不要寫進 `README.md`**，僅在最終回覆中獨立列出。

請讀取 [references/github-metadata.md](references/github-metadata.md) 與 [references/seo-best-practices.md](references/seo-best-practices.md)，產出：
1. 3 個英文動詞開頭的 Description 候選（≤ 160 字元）與星級評分。
2. 7–9 個精準 Topics（含星級與建議／不建議理由）。
3. 若偵測到已安裝 `gh` CLI 且目錄為 GitHub 倉庫，提供 `gh repo edit` 指令供使用者確認後執行（`git` 無法修改平台元資訊）。

### Phase 4：自動化檢查與交付

交付前執行內建檢查腳本驗證產出的 README：

```bash
python "<本SKILL所在目錄>/scripts/lint_readme.py" "<README.md路徑>"
git status --short
```

最終回覆只精簡說明：修改內容、驗證結果（含評分與 lint 結果）、GitHub 元資訊建議，以及是否需使用者確認執行 `gh repo edit`。
