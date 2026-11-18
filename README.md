<div align="center">

# GitHub README Generator

**為開源專案與 Monorepo 生成高信噪比的作品集級門戶頁面。**

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](./LICENSE)
[![Format: Standard-Readme](https://img.shields.io/badge/Format-Standard--Readme-brightgreen.svg)](https://github.com/standard-readme/standard-readme)
[![Doc Architecture: Diátaxis](https://img.shields.io/badge/Docs-Diátaxis-orange.svg)](https://diataxis.fr/)

</div>

---

## 專案簡介

GitHub README Generator 是一個專為開源專案首頁設計的 Agent Skill。

它拒絕樣板化的功能拼貼與裝飾性 Emoji 堆砌。Skill 在觸發時會主動分析專案原始碼與配置，識別專案型態（單一函式庫、Monorepo 多套件、CLI 基礎設施或全端應用），提煉核心價值主張與技術取捨，並依循 Standard-Readme 與 Diátaxis 架構規範，生成一份兼具 15 秒閱讀效率與作品集質感的開源門戶首頁。

## 解決痛點

許多具備優秀技術架構的專案，往往受困於以下問題：

- **首頁資訊過載**：將所有 API 參數、配置設定與完整手冊硬塞入 README，讀者無法在 15 秒內理解價值與用途。
- **視覺噪音干擾**：氾濫的 Emoji 裝飾、無效狀態徽章與社交名片，稀釋了工程師對核心技術的注意力。
- **單一模板硬套**：使用相同格式處理單一函式庫與大型 Monorepo，導致子模組權責不清、跨包建置與啟動路徑模糊。
- **缺乏客觀背書**：充滿主觀自誇的行銷辭彙，卻缺少技術取捨（Trade-offs）與效能數據支撐。

本工具針對上述問題反其道而行：少說廢話，以高信噪比的結構化排版呈現真實價值。

## 方案對比與技術取捨

| 比較維度 | 本 Skill 生成策略 | 傳統樣板生成器 | 一般 AI 對話生成 |
|----------|-------------------|----------------|------------------|
| 專案理解方式 | 深度讀取原始碼與依賴配置 | 僅依賴問答填空 (CLI Prompts) | 僅憑單次對話提示詞發揮 |
| 排版視覺風格 | 嚴格純文字質感，零 Emoji | 預設包含大量圖示與 Emoji 裝飾 | 隨機夾雜裝飾符號與口號 |
| 架構適用規模 | 支援單套件至多套件 Monorepo | 通常僅適用簡單單一專案 | 架構單一，難以處理複雜工作區 |
| 深度文件策略 | 依 Diátaxis 四象限導引分流 | 全文堆疊在單一檔案內 | 缺乏文件目錄規劃意識 |
| 外部依賴負擔 | 零外部依賴，純 Agent 邏輯 | 需安裝 CLI 或全域套件 | 無 |

## 核心優勢

- **四大型態精準適配**：自動辨識單一函式庫、Monorepo 工作區、CLI/基礎設施或全端應用，匹配最適敘事結構。
- **極度克制純文字排版**：全面禁用裝飾性 Emoji 與無用圖標，依賴嚴謹的標題層級與表格展現專業工程質感。
- **Diátaxis 文件體系橋接**：在 README 建立門戶樞紐（Documentation Hub），將新手教學、任務指南、規格參考與原理解析引流至 `docs/`。
- **客觀技術取捨呈現**：內建方案對比矩陣與基準測試（Benchmark）區塊，以客觀數據與邊界分析取代空洞口號。
- **GitHub 搜尋與引用優化**：依照評分標準推薦 3 組動詞開頭的 Description，並篩選 7 至 9 個高價值 Topics。

## 執行流程

當在 Agent 中觸發此 Skill 時，會依序執行 5 個標準階段：

```text
Phase 0    專案閱讀與模式識別（掃描 package 配置、目錄與導出介面，識別專案型態）
Phase 1    專案故事與定位提煉（萃取價值主張、目標受眾、核心承諾與技術取捨）
Phase 2    README 模組化組裝（依型態組裝，嚴格無 Emoji 純文字質感）
Phase 3    GitHub 元資訊建議（生成具備評分機制的 Description 與 Topics 推薦）
Phase 4    驗證與交付（驗證排版節奏、相對路徑可信度與社群合約建議）
```

## 快速開始

本 Skill 遵循標準 Agent Skill 規範，可在各主流 AI 程式輔助與 Agent 環境（如 Codex、Claude Code、Cursor、Antigravity、OpenCode 等）的終端機或對話框中直接下達指令觸發：

```text
/readme-generator 幫我把這個專案的 README 做成作品集級專案首頁
```

### 常見調用情境

- **指定大型 Monorepo 門戶**：
  ```text
  /readme-generator 幫這個 Monorepo 生成包含子套件目錄與 Diátaxis 導航的首頁
  ```
- **精簡現有過長的 README**：
  ```text
  /readme-generator 優化我現有的 README，去除多餘裝飾並加入技術取捨表
  ```

## 專案結構

```text
readme-generator/
├── SKILL.md                          # Agent 核心大腦、判斷邏輯與組裝規範
├── README.md                         # 本專案說明首頁
├── CHANGELOG.md                      # 版本變更紀錄
├── LICENSE                           # MIT 授權條款
└── references/                       # 參考規範目錄
    └── seo-best-practices.md         # GitHub Description 與 Topics 推薦策略指南
```

## 授權條款

本專案採用 [MIT](./LICENSE) 授權條款。
