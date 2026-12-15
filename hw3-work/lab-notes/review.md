# 初掃告警人工判讀與修補提案

> 2026-12-15；掃描版本：`codex/p1-06-staging` / `6f532b8`，Next.js 開發模式。ZAP 只向 `127.0.0.1:3001` 發出 `GET /`、`GET /api/weather`；Semgrep 只掃本機 Git 追蹤的 `app`、`lib`、`components`。以下未驗證任何利用鏈。

## 工具結果

| 工具 | 原始證據 | 結果與界限 |
|---|---|---|
| ZAP 2.17.1 被動掃描 | [計畫](zap-passive-local3001.yaml)、[完整 log](../evidence/command-logs/PL-015_zap-before.log)、[JSON 報告](../evidence/scan-before/PL-013_zap-passive.json) | 4 種安全告警、1 筆資訊提示；只涵蓋兩個 GET 路由及其回應 |
| Semgrep 1.189.0 `p/default` | [完整 log](../evidence/command-logs/PL-012_semgrep-before.log)、[JSON](../evidence/scan-before/PL-012_semgrep.json) | 16 個 Git 追蹤檔、210 條適用規則、0 筆發現；不代表程式碼無弱點 |
| `npm audit` | [完整清單](../evidence/scan-before/PL-016_npm-audit.json)、[production 清單](../evidence/scan-before/PL-018_npm-audit-prod.json) | 全部 12 筆套件公告；排除 dev 後 3 筆（critical 1、high 2）；公告不等於本站利用成功 |

## ZAP 逐項判讀

| ID | ZAP 告警 | 證據與人工判定 | 修補方向 |
|---|---|---|---|
| F-01 | `10038` 首頁缺 CSP（Medium/High） | [首頁基準標頭](../evidence/baseline/PL-006_home.headers)確無 CSP；屬已確認的防護設定缺口，沒有 XSS 利用證據。GIS 依賴外部圖磚，需避免錯誤政策使地圖失效。 | 加入依實際資源設計的 CSP，驗證首頁、圖磚及瀏覽器 console；若無法兼顧功能，記錄限制而不以寬鬆政策假稱完整防護。 |
| F-02 | `10020` 首頁缺 anti-clickjacking（Medium/Medium） | 首頁無 `X-Frame-Options` 或 CSP `frame-ancestors`；公開 GIS 頁面無嵌入需求，屬已確認設定缺口，未實測可利用情境。 | 設 `frame-ancestors 'none'`／`X-Frame-Options: DENY`，重掃並檢查頁面功能。 |
| F-03 | `10037` 首頁 `X-Powered-By: Next.js`（Low/Medium） | [首頁基準標頭](../evidence/baseline/PL-006_home.headers)確有；屬框架資訊暴露，單獨風險低。 | 以 Next.js 設定關閉；驗證標頭移除。 |
| F-04 | `10021` 首頁及 API 缺 `X-Content-Type-Options: nosniff`（Low/Medium） | 兩個回應標頭皆無，屬已確認設定缺口；目前回應 Content-Type 正確，未發現 MIME 混淆利用。 | 加入 `nosniff`，兩路由同條件重掃。 |
| — | `10109` Modern Web Application（Informational/Medium） | 只是偵測 Next.js 前端特徵，不是漏洞。 | 不修補；報告標記資訊性。 |

## 套件公告判讀

| ID | 套件 | 證據與判定 | 修補方向 |
|---|---|---|---|
| F-05 | 直接依賴 `next@16.3.5` | `npm audit --omit=dev` 回報 critical 且建議可修補版本 `16.5.1`。公告涵蓋多種 Next.js 功能；本站是否觸發各公告路徑未驗證，因此只確認**使用受影響版本**。 | 升級至修補版本，搭配 `eslint-config-next`，核對 lockfile、重跑公告查詢與功能測試。 |
| F-06 | `sharp@0.35.4`、`source-map-js@1.2.1` | 皆為 `next` 鏈下的間接依賴，production audit 各有 high 公告；利用前提未驗證。 | 隨 Next.js 升級及安全的 lockfile 更新處理；核對實際解析版本與重掃結果。 |
| — | `cross-spawn`、`@typescript-eslint/*`、`minimatch`、`zod` 等 | 全量 audit 顯示 dev 工具鏈公告；`cross-spawn` 的列示公告涉及 Windows 行為，本次掃描在 macOS。不得與本站公開 HTTP 風險混為一談。 | 維持在全量重掃與限制欄追蹤；必要時安全地更新相依套件，不使用 `--force`。 |

## 修補前驗收條件

1. F-01～F-04：同模式、同路由重掃；首頁/API 標頭差異有原始檔；瀏覽器無新增 CSP 阻擋或功能退化。
2. F-05～F-06：`package.json` 與 lockfile 解析至修補版本；`npm audit --omit=dev` 降至 0 筆或逐項說明剩餘公告。
3. 所有修補：既有文件變更保持原狀；測試、lint、型別、建置及兩個公開 GET 達預期，失敗如實記錄。

## CSP 重掃殘餘告警（2026-12-15 補充）

重掃後，開發模式有 3 種 ZAP `10055` 強度告警：`script-src unsafe-eval`、`script-src unsafe-inline`、`style-src unsafe-inline`；正式模式只有後兩者。這些是 CSP 指令含較寬鬆允許值的被動告警，**不是已證實 XSS 可利用**。原先缺 CSP、缺防嵌入、缺 `nosniff`、暴露 `X-Powered-By` 的告警已消失。

| 指令 | 目前保留原因 | 嚴格化的實際工作 |
|---|---|---|
| `unsafe-eval` | 僅開發模式啟用。Next.js 官方說明 React 開發偵錯需要它；正式模式的 [HTTP 標頭](../evidence/verification/PL-039_production-home.headers)已不含此值。 | 正式站毋須為此改動；若要求開發模式也清零，須犧牲部分偵錯功能並重新驗證。 |
| `script-src unsafe-inline` | 網站首頁目前是 Next.js 靜態預先產生頁面（見 [build log](../evidence/command-logs/PL-034_build.log)），這版使用官方無 nonce 的 CSP 範例，仍容許 Next 的行內腳本。 | 可改每次請求 nonce 的嚴格 CSP，但需改用動態渲染，重新評估靜態快取、效能與整站功能；或評估仍屬實驗性的 SRI／hash 方案。 |
| `style-src unsafe-inline` | 目前頁面與 Leaflet GIS 的動態樣式需實測逐項盤點；直接禁止行內樣式可能破壞地圖、圖層、控制項或版面。 | 盤點行內 `<style>` 與 `style` 屬性，評估 nonce、hash、`style-src-attr` 或樣式重構，對地圖、底圖切換、響應式版面做回歸測試。 |

因此不是「無法解決」，而是尚未完成會改動渲染方式與 GIS 樣式的嚴格化工作。目前修補只能稱 **CSP 已加入、但強度仍有限**；不可寫成「CSP 全部告警已清除」。依據：[Next.js 官方 CSP 指南](https://nextjs.org/docs/app/guides/content-security-policy)、[ZAP CSP 規則](https://www.zaproxy.org/docs/alerts/10055/)、[開發模式 ZAP JSON](../evidence/scan-after/PL-028_zap-passive.json)、[正式模式 ZAP JSON](../evidence/verification/PL-041_zap-production.json)。
