# 修補後驗收證據

| 驗收項目 | 期望 | 實際 | 判定與證據 |
|---|---|---|---|
| 開發模式首頁/API | 兩個公開 GET 均 200，安全標頭依設定出現 | 兩者均 200；CSP、`DENY`、`nosniff` 出現；`X-Powered-By` 消失 | PASS；[首頁](../evidence/scan-after/PL-026_home.headers)、[API](../evidence/scan-after/PL-027_weather-api.headers) |
| ZAP 同條件重掃 | 原始缺失告警消失，新增告警如實記錄 | 原始 4 種缺失告警消失；新增 3 種 CSP 強度告警 | PASS（改善）／HOLD（CSP 強度）；[前](../evidence/scan-before/PL-013_zap-passive.json)、[後](../evidence/scan-after/PL-028_zap-passive.json) |
| npm 全量／production | 公告數降至 0 或逐項解釋 | 12→0、3→0 | PASS（當日公告查詢）；[前](../evidence/scan-before/PL-016_npm-audit.json)、[後](../evidence/scan-after/PL-036_npm-audit.json) |
| Semgrep | 同版本與規則、無新增發現 | 0→0，兩次均 16 檔／210 條適用規則 | PASS（限定範圍）；[前](../evidence/scan-before/PL-012_semgrep.json)、[後](../evidence/scan-after/PL-035_semgrep.json) |
| 既有測試 | 8 個固定案例通過 | Node 22 首次失敗；明確指定基準 Node 24 後 8/8 通過 | PASS（Node 24）；[首次失敗](../evidence/command-logs/PL-030_npm-test.log)、[重試](../evidence/command-logs/PL-031_npm-test-node24.log) |
| Lint／型別／正式建置 | 退出碼均 0 | 均退出碼 0 | PASS；[lint](../evidence/command-logs/PL-032_lint.log)、[型別](../evidence/command-logs/PL-033_typescript.log)、[build](../evidence/command-logs/PL-034_build.log) |
| 正式模式首頁/API/GIS | 兩個公開 GET 200，地圖與資料清單正常 | HTTP 200；瀏覽器顯示 873 站與 GIS 地圖，無 error／warn console | PASS（觀察時點）；[首頁標頭](../evidence/verification/PL-039_production-home.headers)、[API 標頭](../evidence/verification/PL-040_production-api.headers) |
| 正式模式 ZAP | 標出殘餘 CSP 告警 | `script-src unsafe-inline`、`style-src unsafe-inline` 仍告警 | HOLD（殘餘風險）；[JSON](../evidence/verification/PL-041_zap-production.json) |

即時天氣數值受資料更新影響，不能把數值變化當成安全修補效果。修補前只保存 HTTP／掃描基準，沒有同條件的完整頁面截圖，因此不聲稱具備可比較的前後畫面截圖。
