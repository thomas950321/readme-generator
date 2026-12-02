<div align="center">

# GitHub README Generator

**為開源專案與 Monorepo 生成高信噪比、作品集級的 README 門戶首頁。**

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](./LICENSE)
[![Format: Standard-Readme](https://img.shields.io/badge/Format-Standard--Readme-brightgreen.svg)](https://github.com/standard-readme/standard-readme)
[![Docs: Diátaxis](https://img.shields.io/badge/Docs-Diátaxis-orange.svg)](https://diataxis.fr/)

</div>

---

## 專案簡介

GitHub README Generator 是一個專為開發者與開源專案設計的 Agent Skill。它會主動閱讀專案原始碼與設定檔，識別專案型態（單一函式庫、Monorepo 多套件、CLI／基礎設施或全端應用），提煉價值主張與技術取捨，並依循 Standard-Readme 與 Diátaxis 架構規範，產出能在 15 秒內建立信任感與上手路徑的純文字 README。

## 核心優勢

- **四大型態精準適配**：自動判斷單一函式庫、Monorepo 工作區、系統服務／CLI 或全端應用，切換對應敘事結構與 Diátaxis 文件分流。
- **純文字高信噪比與自動檢查**：嚴禁 Emoji 與裝飾性徽章牆，並內建 `lint_readme.py` 自動驗證 H1 標題、徽章數量上限與相對路徑有效性。
- **GitHub SEO／GEO 元資訊推薦**：針對 Repository Description（≤ 160 字元）與 7–9 個高價值 Topics 提供星級評分建議，並支援以 `gh` CLI 確認後更新。

## 運作原理

觸發技能後，Agent 會依序執行五個階段，並在架構圖能明顯降低理解成本時以輕量 Mermaid 語法呈現：

```mermaid
flowchart LR
    P0["Phase 0: 閱讀原始碼與識別型態"] --> P05["Phase 0.5: 評估 Mermaid 架構圖"]
    P05 --> P1["Phase 1: 提煉 9 項專案故事欄位"]
    P1 --> P2["Phase 2: 依模板組裝 README"]
    P2 --> P3["Phase 3: 產出 GitHub 元資訊建議"]
    P3 --> P4["Phase 4: 執行 lint_readme.py 驗證"]
```

## 快速開始

### 前置需求

- 支援 Agent Skills（`SKILL.md`）的 AI 開發環境（如 Antigravity、Claude Code、Cursor 或 OpenCode）
- Python 3.10 以上版本（用於執行本地檢查腳本）

### 安裝與執行

```bash
# 1. 下載技能倉庫
git clone https://github.com/thomas950321/readme-generator.git

# 2. 複製至全域技能目錄（以 Antigravity 為例）
cp -r readme-generator ~/.gemini/config/skills/readme-generator

# 3. 驗證產出之 README 是否符合純文字與連結規範
python ~/.gemini/config/skills/readme-generator/scripts/lint_readme.py ./README.md
```

安裝完成後，直接在對話中輸入需求即可觸發：

```text
幫我為這個專案生成作品集級的 README.md
```

## 參考文件與專案結構

```text
readme-generator/
├── SKILL.md                          # 核心工作流與設計規範
├── references/
│   ├── templates.md                  # 標準專案與 Monorepo 組裝模板
│   ├── github-metadata.md            # Description / Topics 評分與 gh CLI 指引
│   └── seo-best-practices.md         # GitHub SEO 與 AI 搜尋引用（GEO）規範
├── scripts/
│   └── lint_readme.py                # 自動檢查無 Emoji、Badge 上限與相對路徑
└── evals/
    └── evals.json                    # 代表性場景測試集
```

深入規範請參閱 [組裝模板](./references/templates.md)、[GitHub 元資訊規範](./references/github-metadata.md) 與 [SEO / GEO 最佳實踐](./references/seo-best-practices.md)。

## 授權條款

本專案採用 [MIT 授權條款](./LICENSE)。
