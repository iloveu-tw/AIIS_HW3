# HW3 掃描範圍與基準

## 授權範圍

- 唯一動態標的：本機天氣網站 `http://127.0.0.1:3001/`（等價於 `localhost:3001`）。
- 允許的公開讀取路由：`GET /`、`GET /api/weather`。`/api/refresh` 只做原始碼審查；未授權請求若需驗證，僅限單次、不得帶有效憑證或觸發同步。
- ZAP 不使用 spider、active scan 或自動跟隨外部連結。若無法限制被動分析的目標與背景請求，停用該方式。
- 不掃描其他埠、區域網路、Vercel 正式站、CWA、Neon、Esri、OpenStreetMap 或任何外部網站。
- Semgrep 僅讀取本機原始碼；`npm audit` 屬套件公告查詢，需在報告中與網站動態掃描區分。

## 網站版本與工作樹

| 項目 | 2026-12-15 基準 |
|---|---|
| 原始碼目錄 | `/Users/summer/NCHU_project/AIIS_L03/taiwan-weather-site` |
| Branch / HEAD | `codex/p1-06-staging` / `6f532b8f0d4215a522e47fd3ae88f051bd734e10` |
| 執行模式 | `npm run dev -- -p 3001`；Next.js 16.3.5 開發模式 |
| Node / npm | v24.21.0 / 11.19.0 |
| 既有未提交內容 | `PRE_LIVE_OPTIMIZATION_PLAN.md` 已修改；兩份 UI／README 建議文件及 `docs/2026-10-09-release-handoff.md` 未追蹤。均非本次 HW3 建立，保留原狀。 |
| 首頁 / API | `GET /` 與 `GET /api/weather` 均 HTTP 200；詳見基準標頭與指令 log。 |

修補前需隔離或明確標示上述既有變更；HW3 不修改這些檔案。開發模式的標頭與正式建置可能不同，前後比較須採用同一模式。

## 基準證據

- [環境輸出](../evidence/command-logs/PL-005_baseline-environment.log)
- [首頁指令輸出](../evidence/command-logs/PL-006_home-curl.log)與[HTTP 標頭](../evidence/baseline/PL-006_home.headers)
- [氣象 API 指令輸出](../evidence/command-logs/PL-007_weather-api-curl.log)與[HTTP 標頭](../evidence/baseline/PL-007_weather-api.headers)

目前只確認服務可用與修補前標頭，尚未將任何觀察判定為漏洞。首頁畫面的固定條件截圖仍待保存。
