# Semgrep 靜態掃描判讀

| 階段 | 版本與設定 | 範圍 | 結果 | 原始證據 |
|---|---|---|---|---|
| 初掃 | Semgrep 1.189.0、`p/default`、`--metrics off` | Git 追蹤的 `app`、`lib`、`components`；16 檔、210 條適用規則 | 0 發現、0 解析錯誤 | [log](../evidence/command-logs/PL-012_semgrep-before.log)、[JSON](../evidence/scan-before/PL-012_semgrep.json) |
| 重掃 | 相同版本、規則入口與檔案範圍 | 同上 | 0 發現、0 解析錯誤 | [log](../evidence/command-logs/PL-035_semgrep-after.log)、[JSON](../evidence/scan-after/PL-035_semgrep.json) |

`p/default` 是執行當日從 Semgrep Registry 取得的社群規則入口，報告保留版本、規則數與原始 JSON。沒有發現可供判定為「已修補的 SAST 漏洞」；此結果不涵蓋未追蹤檔、未套用規則、執行期設定及供應鏈公告。相依套件風險另以 `npm audit` 判讀。
