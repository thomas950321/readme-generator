<div align="center">

# GitHub README Generator

**將開源專案的 README 升級為作品集級首頁。**

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](./LICENSE)
[![Skill](https://img.shields.io/badge/Antigravity_Skill-README_Design-c96442.svg)](#快速開始)

</div>

---

## 專案簡介

GitHub README Generator 是一個專門設計來優化開源專案首頁的 Agent Skill。

它拒絕樣板化的功能清單與過度裝飾的排版。它會主動閱讀專案原始碼，提煉專案背景、價值主張與使用路徑，並透過嚴格的降噪設計標準，生成一份能讓專案像「完整作品」般被快速理解的 README 檔案。

## 解決痛點

許多深具價值的專案，經常被冗長的說明、堆砌的 Badge、意義不明的 Emoji，以及像說明書般生硬的結構給埋沒。讀者往往無法在前 15 秒內理解「這是什麼」與「能帶來什麼價值」。這個工具反其道而行：少說廢話，放大核心重點。

## 核心優勢

- **提煉專案故事**：從原始碼中萃取出背景、動機與結果，用精煉的語言說服讀者。
- **極度克制降噪**：嚴格禁止 Emoji 與無用圖標，將注意力完全保留給文字與核心流程。
- **內建架構視覺化**：自帶 `archify` 引擎，若評估專案邏輯複雜，會自動生成高質感的互動式系統架構圖，取代生硬的文字解釋。

## 運作原理

當觸發此 Skill 時，AI Agent 會執行一系列的工作流：先掃描專案並判斷是否適合生成架構圖，接著提煉專案的價值主張，最終組裝出符合 100 分標準的純淨版 README 內容。

### 內部工作流程

![內部工作流程圖](./docs/architecture.svg)
> [查看可互動式工作流程圖](./docs/architecture.html)

## 快速開始

在 Antigravity 終端機或輸入框中，直接對 Agent 下達指令：

```text
幫我把這個專案的 README 做成作品集級專案首頁
```

您可以進一步指定風格要求，例如：

```text
生成一個極簡文件型 README，不要重視覺
```

## 安裝與建置

若要在您的本機環境或設定中加入此 Skill：

```bash
npx skills add https://github.com/geekjourneyx/readme-generator
```

*(註：架構圖生成依賴內部的 `archify` 套件，所有依賴已打包，無需額外安裝外部依賴。)*

## 專案結構

```text
readme-generator/
├── README.md               # 您正在閱讀的作品集級首頁
├── SKILL.md                # Agent 的核心大腦與判斷邏輯
├── docs/                   # 包含自動生成的 JSON 架構定義與 HTML
└── archify/                # 內建的架構圖生成工具包
```

## 致謝

本專案的架構圖生成能力，深度整合並使用了開源專案 [tt-a1i/archify](https://github.com/tt-a1i/archify) 的核心引擎。特別感謝該專案提供的高品質軟體架構視覺化方案。

## 授權條款

本專案採用 [MIT](./LICENSE) 授權條款。

## 維運與交接說明

本 Skill 內部已自帶 `archify` 套件以支援架構圖生成，切勿隨意刪除 `archify/` 目錄。如需擴充架構圖的樣式，請直接更新內建的 JSON Schemas。
