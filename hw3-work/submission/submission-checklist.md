# AIIS HW3 交件核對

| 項目 | 狀態 | 位置／說明 |
|---|---|---|
| 完整 Markdown 報告 | 完成 | [final-security-report.md](final-security-report.md) |
| 單檔 PDF，含前後比較圖 | 完成 | [final-security-report.pdf](final-security-report.pdf)，5 頁、1 張內嵌圖；作業區摘要圖另附 PNG |
| 作業區貼文文字 | 完成 | [結論核心摘要_作業區貼文.md](結論核心摘要_作業區貼文.md) |
| 作業區說明圖片 | 完成 | [HW3_作業區說明圖.png](HW3_作業區說明圖.png)，16:9 PNG |
| 互動式專案流程圖 | 完成 | [HW3_專案流程圖.html](HW3_專案流程圖.html)；單一路徑、5 個可切換章節，節點含核心說明；瀏覽器尺寸檢查通過 |
| 流程圖作業區 PNG | 完成 | [HW3_專案流程圖_作業區.png](HW3_專案流程圖_作業區.png)，1440×900，取自最終 HTML 的本機瀏覽器截圖 |
| 指令、退出碼、失敗重試與判讀 | 完成 | [process-log.md](../lab-notes/process-log.md)、[command-logs](../evidence/command-logs/) |
| 掃描原始資料與修補差異 | 完成 | [evidence](../evidence/)、[diff-review.md](../lab-notes/diff-review.md) |
| 3001 本機可用 | 已確認 | 2026-12-15 本機 GET `/` 回 HTTP 200；使用者亦確認可連線 |
| CSP 剩餘風險揭露 | 完成 | 正式模式尚有腳本與樣式 `unsafe-inline` 告警 |
| GitHub 最終備份 | 已核對 | [AIIS_HW3 的 `main`](https://github.com/iloveu-tw/AIIS_HW3)；交件文件與證據已納入，未納入未關聯的 `Step prompt example.pdf` |

修補前沒有可比對的完整頁面截圖；報告以同條件 HTTP 回應、ZAP 與 npm 原始資料呈現前後差異。沒有對任何外部站台執行動態掃描。
