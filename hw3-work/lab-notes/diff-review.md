# 修補差異審查

2026-12-15；網站分支 `codex/hw3-security`，基礎 commit `6f532b8`。完整程式差異見 [PL-029 Diff](../evidence/verification/PL-029_security-change.diff)，指令、失敗與重試見 [全程紀錄](process-log.md)。

| 檔案 | 對應發現 | 變更與目的 | 副作用檢查 |
|---|---|---|---|
| `next.config.ts` | F-01～F-04 | 加入 CSP、禁止嵌入與 `nosniff`；關閉 `X-Powered-By` | 本機 GET 皆 200，GIS 及 873 站正常；正式模式仍有 `unsafe-inline` 告警 |
| `package.json` | F-05 | `next` 與 `eslint-config-next` 由 16.3.5 升至 16.5.1 | 測試、lint、型別及 build 通過 |
| `package-lock.json` | F-05～F-06 | 隨直接依賴升級及 `npm audit fix` 更新間接依賴 | 全量與 production audit 皆 0 筆；實際 `sharp` 0.35.6、`source-map-js` 1.3.0 |
| `AGENTS.md` | 升級副產物 | Next 16.5.1 CLI 在 `next dev` 自動增補代理升級提示；不列為安全修補 | 不含網站執行邏輯；與使用者既有未提交文件分開核對 |

網站工作樹在 HW3 前已有 `PRE_LIVE_OPTIMIZATION_PLAN.md` 修改及三份未追蹤文件；本次未修改或納入安全修補 Diff。`git diff --check` 退出碼 0。未合併 `main` 或部署正式網站。
