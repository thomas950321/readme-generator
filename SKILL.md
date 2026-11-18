---
name: readme-generator
description: 為 GitHub 專案生成作品集級與大型開源專案級 README.md。吸收 Standard-Readme 規範與 Diátaxis 四象限文件架構，支援單一函式庫、Monorepo 多套件、CLI/系統基礎設施與全端應用。適用於「幫我寫 README」「生成 README」「優化 README」「大型專案文檔」「README 最佳實踐」「專案首頁」「開源說明」等請求。輸出包括克制的 README 敘事、Diátaxis 文件樞紐、對比矩陣、MIT 授權條款、GitHub Description 和 Topics 推薦、推薦星級，以及選用 gh CLI 更新建議。重點是幫專案講清自己的故事與定位，避免套模板、堆資訊和過度設計。全面使用繁體中文且嚴格不使用任何 Emoji。
---

# GitHub README Generator

README 是專案的第一張作品集頁面。它不是說明書的目錄，也不是功能清單的容器。它要在很短時間內回答三件事：

1. 這是什麼。
2. 為什麼值得看。
3. 我怎麼開始使用。

本 Skill 的目標是生成 **100 分 README 作品**：清楚、有審美、克制、可信，能讓專案像一個完整作品一樣被理解。

---

## 第一性原理

README 是信任入口和路徑入口，不是完整文件。在大型開源專案（如 10k+ stars 或多套件 Monorepo）中，README 扮演的是**登陸門戶與導航樞紐（Routing Hub & Landing Page）**，而不是塞滿所有 API 規格的巨型文字百科。它應該幫助第一次打開儲存庫的人在 15 秒內做出精確判斷：

1. 這個專案解決什麼問題（定位與價值）。
2. 它適不適合我（能力邊界、方案對比與技術取捨）。
3. 我是否能馬上執行、安裝或繼續深入了解（最短上手路徑與清晰的文件分流）。

大型成功專案的共同特徵：
- **README 作為樞紐**：保持輕量、聚焦與高信噪比，將深層內容按 Diátaxis 架構分流至專門文件夾。
- **漸進式揭露（Progressive Disclosure）**：頂層一句話定位與 3 步以內快速開始；中層架構與核心取捨；底層指引分流至子模組、深度手冊與社群規範。
- **可信背書而非空話**：透過客觀對比表（Trade-off Matrix）、基準測試數據（Benchmark）與架構圖說話，不自誇。

本 Skill 的核心取捨：README 講清專案，結構排版服務理解，不替代理解。

---

## 作品標準

用下面的評分表約束所有輸出：

| 維度 | 分值 | 判斷標準 |
|------|------|----------|
| 15 秒理解 | 25 | 首頁能看懂專案名、價值、定位與適用對象 |
| 專案故事與取捨 | 20 | 講清背景痛點、核心結果，以及相較現有方案的客觀權衡 |
| 排版與結構 | 20 | 結構清晰、段落節奏分明，善用表格與架構圖，無無用堆砌 |
| 快速開始 | 15 | 安裝和使用路徑極短（≤ 3 步驟）、參數明確、可直接複製驗證 |
| 可信產物與生態 | 10 | 展示真實輸出、測試覆蓋、Benchmark 或清晰的子模組導航 |
| 克制降噪 | 10 | 嚴格純文字質感（無 Emoji）、去掉重複口號、過度解釋與社交堆飾 |

低於 90 分的 README 不交付；先刪噪音、放大重點、重排敘事。

### 高星與大型專案基線

向頂級開源專案學習這些核心結構：

- 專案名 + 一句話核心價值主張。
- 少量必要狀態標籤（Build、Release/Version、License），拒絕裝飾性徽章牆。
- 最短可執行上手範例靠前（30 秒內可在本機產生具體結果）。
- 複雜專案提供高層級架構圖與模組導覽表。
- 深度技術規格橋接至 Diátaxis 四象限文件體系（`docs/tutorials`, `docs/how-to`, `docs/reference`, `docs/explanation`）。
- 貢獻、安全政策、版本發布與授權條款遵循開源社群標準合約（單獨關聯至 `CONTRIBUTING.md`, `SECURITY.md`, `LICENSE` 等）。

不要把 README 寫成設計宣言、完整說明書、功能牆、社交名片或內部工作流程報告。

---

## 設計原則

### 必須堅持

- H1 必須是專案正式名稱，緊跟一句價值主張。
- README 開頭先講專案價值，再放安裝細節。
- 對功能的描述要具體，但不誇張；能用結果說明就不要自誇。
- 對作者和授權條款保持簡潔，不做社交名片堆砌。

### 必須避免

- ASCII 藝術標題。
- 任何 Emoji 或圖示/圖標裝飾（如 💡, 🎯, ✨, ⚙️, 🚀, 📁, 📜, 👥, 🤖, 🔌, 📦 等），全文必須保持純文字質感。
- 大段「我們很專業」的空話。
- 把 README 寫成完整產品手冊；詳細文件應放到 `docs/`。

### 語言與圖示硬性規範 (Language & Emoji Policy)

1. **語言約束**：生成之 README 與所有對外文件**預設全面使用繁體中文（Traditional Chinese）**，除非使用者明確要求其他語言。
2. **圖示約束 (No Icons / No Emojis)**：**嚴禁使用任何 Emoji 或圖示/圖標符號**。包含標題 (H1-H6)、列表項目 (Bullet points)、按鈕標籤與正文段落，一律不得包含任何 Emoji 或 Unicode 符號裝飾。

---

## 整體流程

```
Phase 0    專案閱讀和模式識別
Phase 1    專案故事與定位提煉
Phase 2    README 組裝
Phase 3    GitHub 元資訊建議
Phase 4    驗證和交付
```

---

## Phase 0: 專案閱讀和模式識別

先讀取專案，而不是直接寫模板。

檢查：

```bash
ls
find . -maxdepth 2 -type f | sed 's#^\./##' | sort | head -80
```

優先讀取：

- `README.md`
- `package.json` / `pnpm-workspace.yaml` / `pyproject.toml` / `go.mod` / `Cargo.toml`
- `docs/` 目錄結構
- 主要入口檔案與導出介面
- 範例、演示與測試案例

### 專案型態識別 (Project Archetypes)

大型開源專案依性質適用不同的敘事與架構策略：

| 專案型態 | 識別特徵 | README 核心重心 |
|----------|----------|-----------------|
| 單一函式庫 / SDK | 單一 package 檔、大量 API 導出、輕量 CLI | 最小可重現範例 (MRE)、API 快速索引、效能 Benchmark、生態相容性 |
| Monorepo 多套件 | 包含 `packages/`、`apps/`、workspaces 設定 | 頂層導航樞紐、子模組對照矩陣、Workspace 構建與子包單獨啟動指令、Changeset 發布機制 |
| 系統服務 / CLI / 基礎設施 | Dockerfile、Compose、K8s 配置、守護行程、CLI 參數 | 前置依賴 (Prerequisites)、一鍵啟動指令、系統架構圖、核心設定檔說明、健康檢查 |
| 全端產品 / 應用程式 | 前後端目錄分離、UI 元件、資料庫遷移腳本 | 核心價值與介面預覽、本機開發環境依賴、`.env` 配置、資料庫遷移與啟動流程 |

### 開源標準檔案合約 (Standard Repository Contract)

大型專案切忌將所有資訊塞入 `README.md`。必須在專案根目錄做好職責劃分：

- `README.md`：專案門面、價值主張、快速開始、架構導覽、Diátaxis 文件樞紐。
- `CONTRIBUTING.md`：開發環境架設、分支管理、測試規範、PR 與 Commit 規範（README 只需留簡短連結）。
- `SECURITY.md`：漏洞通報通道與安全政策。
- `CODE_OF_CONDUCT.md`：社群行為準則。
- `CHANGELOG.md`：版本變更歷程與重大更動（Breaking Changes）。
- `docs/`：依 Diátaxis 四象限體系（教學、指南、參考規格、架構解釋）承接深度內容。

### 場景與策略

| 場景 | 判斷方式 | 策略 |
|------|----------|------|
| 新建 README | 沒有 README，或 README 很短 | 依專案型態完整生成，保持最短行動路徑 |
| 升級 README | 已有 README，有有效內容 | 保留專案專有知識，重組為清晰的門戶樞紐 |
| 重構大型專案 | 內容膨脹、超過數百行、資訊混雜 | 提煉出 15 秒核心，將深度細節外移至 Diátaxis 目錄與標準合約檔 |

升級現有 README 時，不要刪除使用者已有的關鍵內容。先提取可保留內容，再重排。

### 降噪審查

寫 README 前先標記哪些內容應外移或刪除：

| 內容 | 預設處理 |
|------|----------|
| 設計評分表、工作原則、內部方法論 | 放在 `SKILL.md` 或 `docs/`，不進 README |
| 生成檔案樹、模板變數、腳本細節 | 只在使用者需要開發文件時保留 |
| 過多社交連結 | 只留 GitHub / 主頁等核心入口 |
| 太泛的功能列表 | 合併成 3 個結果導向能力 |
| 安裝前的長背景 | 縮短，快速開始提前 |

---

## Phase 1: 專案故事與定位提煉

採集或推斷 9 個關鍵欄位：

| 欄位 | 說明 |
|------|------|
| `project_name` | 專案正式名稱 |
| `tagline` | 一句話價值主張，短、有判斷、無形容詞堆砌 |
| `archetype` | 專案型態（單一函式庫/SDK、Monorepo、CLI/系統服務、全端應用） |
| `origin` | 出現背景與痛點：為解決什麼具體問題而生 |
| `audience` | 誰會用它，適用於哪些場景 |
| `promise` | 幫使用者達成什麼明確結果 |
| `tradeoffs` | 與替代方案的客觀差異、自身設計權衡與邊界 |
| `proof` | 真實能力、最小可複製範例、Benchmark 數據或輸出成果 |
| `start` | 最短上手路徑（≤ 3 個命令在本機跑起來） |

不要問過多問題。能從專案程式碼與配置推斷就直接推斷；只有當架構邊界或商業定位不明確時才與使用者確認。

---

## Phase 2: README 組裝

依專案型態選擇合適的組裝結構。全文嚴格保持**純文字質感，嚴禁使用任何 Emoji 或圖標**，全面使用繁體中文。

### 結構 A：標準專案結構（函式庫、CLI、輕量應用）

```markdown
<div align="center">

# 專案名稱

**一句話價值主張**

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](./LICENSE)
[![Build Status](https://img.shields.io/badge/Build-Passing-brightgreen.svg)]()
[![Version](https://img.shields.io/badge/Version-1.0.0-informational.svg)]()

</div>

---

## 專案簡介

[2-3 句話講清專案定位、解決的核心問題與最終成果。]

## 核心優勢

- 優勢一：說明具體能力與實質價值。
- 優勢二：說明具體能力與實質價值。
- 優勢三：說明具體能力與實質價值。

## 系統架構

[2-4 行純文字講清運作流程，或以簡潔的文字/ASCII流程輔助說明。]

## 快速開始

### 前置需求

- [列出必要環境與工具版本，如 Node.js >= 20, Python >= 3.11, Docker]

### 安裝與執行

```bash
# 1. 複製專案
git clone https://github.com/OWNER/REPO.git
cd REPO

# 2. 安裝依賴
pnpm install

# 3. 啟動服務
pnpm dev
```

## 最小使用範例

```typescript
// 展示最精簡、可直接複製執行的調用代碼
import { createClient } from "my-project";

const client = createClient();
const result = await client.execute();
console.log(result);
```

## 文件導覽

- [快速入門教學](./docs/tutorials/getting-started.md)
- [實戰指南](./docs/how-to/deploy.md)
- [API 規格參考](./docs/reference/api.md)
- [架構設計原理](./docs/explanation/architecture.md)

## 社群與貢獻

請參閱 [貢獻指南](./CONTRIBUTING.md) 與 [行為準則](./CODE_OF_CONDUCT.md)。若發現安全漏洞，請參閱 [安全政策](./SECURITY.md)。

## 授權條款

本專案採用 [MIT 授權條款](./LICENSE)。
```

---

### 結構 B：大型專案與 Monorepo 結構（多套件、企業級基礎設施）

```markdown
<div align="center">

# 專案名稱

**一句話價值主張**

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](./LICENSE)
[![CI Status](https://img.shields.io/badge/CI-Passing-brightgreen.svg)]()
[![Workspaces](https://img.shields.io/badge/Workspaces-pnpm-orange.svg)]()

</div>

---

## 專案概覽

[說明該儲存庫為整合型 Monorepo 還是分散式服務，容納哪些核心子系統，以及其背後的架構哲學。]

## 工作區架構與套件目錄

本儲存庫採用 Monorepo 結構管理，各套件的權責分工如下：

| 目錄路徑 | 套件名稱 | 類型 | 說明 |
|----------|----------|------|------|
| `packages/core` | `@scope/core` | 核心函式庫 | 核心演算法與狀態引擎 |
| `packages/cli` | `@scope/cli` | 命令列工具 | 開發者終端交互工具 |
| `apps/web` | `web-portal` | 前端應用 | 使用者操作介面 |
| `docs` | `documentation` | 文件網站 | Diátaxis 四象限文件庫 |

## 核心架構與資料流

[以簡明文字或拓撲流程說明核心模組互動關係，例如：Web Portal -> Core Engine -> Event Bus -> Storage]

## 開發者快速上手

### 1. 工作區初始化

```bash
git clone https://github.com/OWNER/REPO.git
cd REPO
pnpm install
```

### 2. 常見工作區指令

```bash
# 建置所有子套件
pnpm build

# 執行全域單元測試
pnpm test

# 單獨啟動特定應用（例如 Web 前端）
pnpm --filter web-portal dev
```

## 技術方案對比與取捨

| 維度 | 本專案 | 傳統方案 A | 替代方案 B |
|------|--------|------------|------------|
| 核心定位 | 輕量化無狀態架構 | 重型分散式叢集 | 本機單機工具 |
| 記憶體開銷 | 極低 (< 50MB) | 高 (> 500MB) | 中等 (~150MB) |
| 上手學習曲線 | 5 分鐘快速開始 | 需配置複雜叢集 | 簡易 |
| 適用場景 | 高併發輕量任務 | 超大規模離線運算 | 單機開發調試 |

## 文件導覽樞紐 (Diátaxis)

我們將深入的技術文件分流至專屬目錄，方便讀者依需求查閱：

- 入門教學 (Tutorials)：[新手 5 分鐘端到端實作](./docs/tutorials/first-steps.md)
- 任務指南 (How-To)：[如何設定生產環境叢集](./docs/how-to/production-setup.md)
- 規格參考 (Reference)：[CLI 指令與設定檔完整規範](./docs/reference/cli-options.md)
- 設計解析 (Explanation)：[核心狀態機架構決策與邊界](./docs/explanation/state-machine.md)

## 開發規範與版本發布

- 貢獻指引：請詳閱 [CONTRIBUTING.md](./CONTRIBUTING.md)。
- 漏洞通報：請參閱 [SECURITY.md](./SECURITY.md)。
- 版本策略：採用 Changesets 進行子套件獨立語意化版本管理（Semantic Versioning），變更紀錄詳見 [CHANGELOG.md](./CHANGELOG.md)。

## 授權條款

[MIT](./LICENSE)
```

---

### 模組化增強元件規範

如果專案有特殊深度需求，可按需將以下組件插入上述結構中：

#### 1. 基準測試與效能驗證 (Benchmark / Performance)

大型專案不寫空洞口號，用客觀測試數據背書：

```markdown
## 效能基準測試

測試環境：Ubuntu 22.04 LTS, AMD EPYC 7763, 16 vCPU, 64GB RAM。

| 處理情境 | 本專案延遲 (p99) | 吞吐量 (ops/sec) | 記憶體佔用 |
|----------|------------------|------------------|------------|
| 10k 併發事件寫入 | 4.2 ms | 125,000 | 85 MB |
| 100k 向量索引檢索 | 11.8 ms | 48,000 | 310 MB |

> 基準測試重現指令：`pnpm bench`
```

#### 2. 進階漸進式揭露折疊塊 (Details Block)

當設定檔或相容性清單過長時，使用原生 HTML `<details>` 避免首頁資訊過載：

```markdown
<details>
<summary>展開查看支援的環境相容性矩陣</summary>

| 平台 / 執行環境 | 最低支援版本 | 驗證狀態 |
|-----------------|--------------|----------|
| Node.js | >= 18.0.0 | 已通過 CI 驗證 |
| Bun | >= 1.0.0 | 已通過 CI 驗證 |
| Deno | >= 1.35.0 | 實驗性支援 |

</details>
```

---

### 組裝守則

- **徽章嚴控**：頂部 badge 不得超過 3-4 個（例如 License, CI, Version）。嚴禁無實質資訊的裝飾徽章。
- **純文字原則**：標題、列表項目、表格一律不出現 Emoji，依靠嚴謹的版面節奏感展現專業。
- **路徑可信度**：所有相對路徑（如 `./docs/...`, `./CONTRIBUTING.md`）必須為真實存在或即將建立的檔案，避免失效死連結。

---

## Phase 3: GitHub 元資訊建議

Repository Description 和 Topics 是 GitHub 搜尋、Trending 關聯、AI 搜尋引用和人工快速判斷的入口。它們不是 README 內容，不要寫進 `README.md`；只在最終回覆裡作為獨立建議輸出。

### First-principles 目標

- **Description** 回答：這個專案為誰創造什麼結果。
- **Topics** 回答：這個專案應該被放進哪些搜尋桶。
- **推薦數量** 由訊號品質決定，不追求多；高品質 7-9 個通常優於鋪滿 20 個。
- **Trending / SEO / GEO** 三者平衡：既要涵蓋熱門搜尋詞，也要保持專案事實準確，方便 AI 引用。

### Description 生成規則

生成 3 個候選，並逐個打分：

```text
[Verb] [specific outcome] for [audience] — [1-3 precise keywords]
```

硬約束：

- 英文優先，≤ 160 字元。
- 動詞開頭：Design / Generate / Build / Create / Convert / Automate。
- 包含專案最核心的 2-3 個關鍵字。
- 不用 emoji、驚嘆號、行銷形容詞。
- 不寫無法從專案事實支撐的能力。

評分：

| 維度 | 分值 | 判斷 |
|------|------|------|
| 準確性 | 40 | 是否忠於專案真實能力 |
| 搜尋價值 | 25 | 是否涵蓋 GitHub / Google 常搜尋詞 |
| AI 可引用性 | 20 | 是否能被 ChatGPT / Claude / Perplexity 直接理解 |
| 克制程度 | 15 | 是否沒有誇張和廢話 |

星級：

| 分數 | 星級 |
|------|------|
| 90-100 | 5 星，推薦使用 |
| 80-89 | 4 星，可用但可再精簡 |
| 70-79 | 3 星，只適合備選 |
| < 70 | 不推薦 |

### Topics 生成規則

先建立候選池，再篩選最終推薦。

候選來源：

- 專案類型：`agent-skill`, `cli-tool`, `developer-tools`, `documentation`
- 應用領域：`readme`, `github-readme`, `open-source`, `portfolio`
- 當前趨勢：AI agent、developer tooling、documentation automation
- 專案實際檔案和 README 敘事中出現的關鍵字

篩選規則：

- 推薦 7-9 個，不超過 10 個，除非專案確實橫跨多個明確領域。
- Topic 必須小寫，只用字母、數字和 hyphen。
- 刪除太泛的詞：`software`, `tool`, `app`, `github`, `project`, `ai`。
- 刪除重複詞：`readme` 和 `github-readme` 可以共存；`open-source` 和 `opensource` 只留一個。
- 不為追熱門添加不真實 topic。

每個 topic 給出星級和理由：

| 星級 | 含義 |
|------|------|
| 5 星 | 強相關、高搜尋價值、應加入 |
| 4 星 | 相關且有發現價值，可加入 |
| 3 星 | 有一定關係，但不夠核心 |
| 2 星 | 相關性弱，通常不推薦 |
| 1 星 | 噪音，不加入 |

輸出格式：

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

### 選用 gh CLI 更新

如果使用者安裝了 `gh`，當前目錄已經是 Git 儲存庫，並且能解析 GitHub remote，可以建議使用者讓 Agent 用 `gh repo edit` 更新。不要擅自更新；必須先給出將執行的內容並等待使用者確認。

檢查：

```bash
gh --version
git remote -v
```

建議命令格式：

```bash
gh repo edit OWNER/REPO \
  --description "<final-description>" \
  --add-topic topic-one \
  --add-topic topic-two \
  --add-topic topic-three
```

如果需要替換舊 topics，先讀取當前 topics，再只移除明確不推薦的項目：

```bash
gh repo view OWNER/REPO --json description,repositoryTopics
gh repo edit OWNER/REPO --remove-topic old-topic --add-topic new-topic
```

### 說明：git 不能更新儲存庫元資訊

`git` 命令不能修改 GitHub 儲存庫的 Description 或 Topics。原因：Description 和 Topics 是 GitHub 平台元資訊，不是 Git 儲存庫裡的 commit、branch、tag 或 remote 設定。

`git remote -v` 只能用來識別 `OWNER/REPO`，不能用來更新元資訊。

如果沒有 `gh`，只給出推薦值，讓使用者到 GitHub 頁面手動更新；不要提供複雜備選命令。

不要用 README 檔案保存這些推薦；它們屬於交付時對使用者的操作建議。

---

## Phase 4: 驗證和交付

交付前必須驗證：

```bash
git status --short
```

檢查清單：
- 格式純淨度：全文絕無任何 Emoji 或圖標符號裝飾，全繁體中文輸出。
- 連結有效性：README 中引用的相對路徑（如 `./docs/...`, `./CONTRIBUTING.md`, `./LICENSE`）皆為可信且清晰的入口。
- 15 秒閱讀動線：H1 名稱、一句話價值主張、快速上手與架構導覽順序符合讀者行動認知。

若為大型專案或 Monorepo，在最終回覆中除交付 README.md 外，亦可建議使用者建立對應之社群合約檔案（如 `CONTRIBUTING.md`、`SECURITY.md`、Diátaxis `docs/` 目錄骨架）。

最終回覆只說清楚：

- 改了什麼。
- 結果怎樣。
- 哪些驗證跑過。
- 是否還有需要使用者決定的點。

不要把實現細節和冗長過程寫給使用者。
