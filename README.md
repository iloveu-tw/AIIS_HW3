# AIIS HW3｜天氣網站安全掃描與修補

## 作業標的

- 網站原始碼：本機既有的 `taiwan-weather-site` 專案；[GitHub 原始碼倉庫](https://github.com/iloveu-tw/0921_TW_weather_site)。HW3 安全修補已透過 [PR #8](https://github.com/iloveu-tw/0921_TW_weather_site/pull/8) 合併至 `main`。
- [Live Demo Site](https://taiwan-weather-site.vercel.app/) 僅供辨認原網站，本作業未對其掃描或驗證。
- 唯一允許的動態掃描目標：`http://localhost:3001`（或本機等價位址 `http://127.0.0.1:3001`）。
- `localhost:3000` 是其他服務；正式站、CWA、Neon、地圖供應商及任何外部站台都不屬於掃描範圍。
- GitHub 備份倉庫：[iloveu-tw/AIIS_HW3](https://github.com/iloveu-tw/AIIS_HW3)。

## 作業進度

已完成本機 3001 的基準確認、ZAP 被動初掃、Semgrep／npm 公告檢查、網站修補、同條件重掃與功能驗收。原始四種 ZAP 標頭告警消失，正式模式仍有兩種 CSP 強度告警；完整結果與限制見[最終 Markdown 報告](./hw3-work/submission/final-security-report.md)及[內嵌圖表的 PDF](./hw3-work/submission/final-security-report.pdf)。本機報告與證據是否已備份至 GitHub，須以遠端 commit 核對，不以此進度敘述代替。

作業區可直接使用[結論核心摘要](./hw3-work/submission/結論核心摘要_作業區貼文.md)及[說明圖片](./hw3-work/submission/HW3_作業區說明圖.png)。

[HW3 互動式專案流程圖](./hw3-work/submission/HW3_專案流程圖.html)以 archify 製作，主圖是單一路徑，頂端五個章節可逐段切換，也可按「Play story」輪播；每個節點標示核心動作，章節提供重點說明。另附[作業區 PNG 圖](./hw3-work/submission/HW3_專案流程圖_作業區.png)。原始[流程圖規格](./hw3-work/lab-notes/hw3-project-workflow.archify.json)與[最新版瀏覽器檢查回執](./hw3-work/evidence/command-logs/PL-052_archify-visual-check.json)一併保存。繁體中文為圖面內容語言，工具內建操作介面使用英文。

## 目錄

```text
AIIS_HW3/
├── README.md
├── HW3_完整執行計畫.md
├── HW3_天氣網站安全掃描與修補_執行規劃.md
├── aiis-hw3-labs-table.md
├── AIIS_HW3.pdf
├── AIIS_Security_Whitepaper.pdf
├── iLearning_AIIS_HW3.png
├── 20261207_課程筆記.txt
├── 20261207_上課錄音.txt
├── AIIS-HW3_notes.txt
├── Hands-On-Artificial-Intelligence-for-Cybersecurity-master/
├── Hands-On-Artificial-Intelligence-for-Cybersecurity-master-20261207T114401Z-1-001.zip
└── hw3-work/
    ├── lab-notes/       # 全程 process-log、架構、判讀、差異與驗收紀錄
    ├── evidence/        # 基準、完整指令 logs、初掃、重掃與前後視覺證據
    └── submission/      # 最終報告與交件核對
```

完整的步驟、Lab 01–18 對照、驗收標準、工具候選、停止條件與 GitHub 備份流程見 [HW3 完整執行計畫](./HW3_完整執行計畫.md)。計畫已與 [Gemini Notebook 整理的 Lab 總表](./aiis-hw3-labs-table.md)交叉核對；[初版執行規劃](./HW3_天氣網站安全掃描與修補_執行規劃.md)保留規劃形成過程。工作產出依 `SCAN → PROPOSE → FIX → RE-SCAN → VERIFY` 建立證據鏈。

每個階段的實際指令、退出碼、完整 log 與重點摘要收錄於[全程執行紀錄](./hw3-work/lab-notes/process-log.md)及其連結的證據檔；最終報告以可追溯的表格、HTTP 差異與工具結果圖表呈現成果。修補前沒有同條件的完整頁面截圖，報告已明示此限制。

課堂口述中與 Whitepaper、HW3 有關的內容，見 [2026-12-07 上課錄音重點整理](./hw3-work/lab-notes/20261207_上課錄音_Whitepaper與HW3重點整理.md)。

## GitHub 備份原則

本倉庫保存 HW3 教材、規劃、經檢查的掃描證據與交件成果；網站原始碼仍由原有的天氣網站倉庫管理，不複製進此倉庫。上傳前須檢查檔案清單並遮蔽秘密與不必要的敏感資訊；含個人行程的課堂清單不納入公開備份。每次上傳後核對遠端 commit 與檔案清單；尚未上傳的內容不得標成「已備份」。
