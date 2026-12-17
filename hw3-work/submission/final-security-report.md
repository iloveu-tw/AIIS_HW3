# AIIS HW3｜台灣氣象網站安全掃描與修補報告

- **作業標的：** 既有 `taiwan-weather-site`，本機 `http://localhost:3001`
- **網站原始碼 GitHub：** [iloveu-tw/0921_TW_weather_site](https://github.com/iloveu-tw/0921_TW_weather_site)
- **Live Demo Site（未掃描）：** [taiwan-weather-site.vercel.app](https://taiwan-weather-site.vercel.app/)
- **本機掃描日期：** 2026 年 12 月 15 日；**GitHub 合併日期：** 2026 年 12 月 17 日（Asia/Taipei）
- **網站修補版本：** 初始分支 `codex/hw3-security`（`d391345`）；整合 PR [#8](https://github.com/iloveu-tw/0921_TW_weather_site/pull/8)；`main` 合併提交 [`29576b7`](https://github.com/iloveu-tw/0921_TW_weather_site/commit/29576b7f6d30b1ce69b78edd6ff7dd8f654470e1)
- **執行環境：** macOS、Next.js 16.3.5 → 16.5.1、Node.js 24.21.0（驗收）、ZAP 2.17.1、Semgrep 1.189.0

> **判讀原則：** 掃描器告警、套件公告、已確認的設定缺口與已證實可利用漏洞是不同層次。本次確認了回應標頭的設定缺口，以及使用受公告影響的套件版本；沒有進行利用驗證，不能宣稱取得系統權限、資料外洩或網站已無弱點。

## 一、作業目標與結果摘要

依 HW3 作業說明、Whitepaper 與課堂補充，本次沿用既有天氣網站，在授權的本機服務完成「界定範圍 → 初掃 → 人工判讀 → 最小修補 → 同條件重掃 → 功能驗收」；每一步的指令、結果及失敗重試均記於[全程執行紀錄](../lab-notes/process-log.md)，原始輸出保留在 `hw3-work/evidence/`。

| 檢查項目 | 修補前 | 修補後 | 本次結論 |
|---|---:|---:|---|
| `npm audit` 全量公告 | 12 筆 | 0 筆 | 當日套件公告已清除；不等於程式無其他弱點 |
| `npm audit --omit=dev` 執行階段公告 | 3 筆 | 0 筆 | Next.js 與間接依賴已更新 |
| ZAP 被動掃描的安全告警種類（開發模式） | 4 種 | 3 種 | 原始四種缺失告警消失；新增三種 CSP 強度告警 |
| ZAP 被動掃描的安全告警種類（修補後正式模式） | 無修補前同模式基準 | 2 種 | `unsafe-inline` 腳本與樣式仍需後續嚴格化 |
| Semgrep 靜態掃描 | 0 筆 | 0 筆 | 限定 16 檔、210 條適用規則的結果 |
| 既有功能測試 | 未於本次修補前重跑 | 8/8 通過 | 使用 Node.js 24；另保留 Node.js 22 首次失敗紀錄 |

作業區另附[繁體中文安全改善摘要圖](./HW3_作業區說明圖.png)，可直接貼入文字說明區。

## 二、標的架構與掃描界線

網站是 **Next.js／React／TypeScript**，公開首頁 `GET /` 由瀏覽器呼叫 `GET /api/weather`，伺服器以唯讀查詢取得 Neon PostgreSQL 的既有測站資料。`/api/refresh` 是帶 Bearer 授權的同步端點，會連到 CWA 並可能更新資料庫，因此本次只做原始碼審查，不送出有效授權請求。實際檔案及資料流見[架構紀錄](../lab-notes/architecture.md)。Whitepaper 中的 Flask、SQLite、FastAPI 是教學示例，沒有套用到此網站。

**唯一動態掃描標的** 是本機 `127.0.0.1:3001`（與 `localhost:3001` 等價）。ZAP 計畫只指定 `GET /` 和 `GET /api/weather`，未配置 spider、active scan、其他本機埠或外部 URL。[Live Demo Site](https://taiwan-weather-site.vercel.app/) 只作瀏覽器功能觀察，**未對其執行資安掃描**。CWA、Neon、Vercel、Esri、OpenStreetMap 均不是掃描標的。`npm audit` 向套件登錄服務查詢公告，不屬於對外部網站的動態安全掃描。完整界線及版本見[scope.md](../lab-notes/scope.md)。

掃描前網站位於 `codex/p1-06-staging`、commit `6f532b8`，以 `npm run dev -- -p 3001` 啟動。原工作目錄已有未提交文件，均非本次產生；HW3 修補另建 `codex/hw3-security` 分支，沒有改動那些文件。12 月 17 日再從當時最新的 `origin/main` 建立隔離 worktree，僅套用三個安全修補檔案，經驗收後由 PR #8 合併至正式分支。

[天氣網站原始碼倉庫](https://github.com/iloveu-tw/0921_TW_weather_site)的 `main` 已納入修補；[PR #8](https://github.com/iloveu-tw/0921_TW_weather_site/pull/8)提供合併及檔案差異紀錄。本作業倉庫的[原始 Diff](../evidence/verification/PL-029_security-change.diff)保留 12 月 15 日本機初次修補；12 月 17 日另因新公告將鎖檔中的 `semver` 6.3.1／7.8.5 更新為 6.3.2／7.8.6，詳見[整合紀錄](../lab-notes/process-log.md)。

## 三、方法、工具與初掃

安全需求依資料完整性、同步授權、錯誤資訊、秘密管理、安全標頭、原始碼及依賴風險、功能回歸編為 R01–R07；各項的控制、驗收與證據來源見[安全需求表](../lab-notes/security-plan.md)。對照課堂的 `SCAN → PROPOSE → FIX → RE-SCAN → VERIFY`：先保存同一開發模式的首頁／API 標頭與工具原始輸出，判讀後才修改網站，最後重跑相同目標與規則。

| 工具與方式 | 執行範圍 | 初掃結果 | 原始資料 |
|---|---|---|---|
| ZAP 2.17.1 被動掃描 | 兩個本機公開 GET；等候 passive queue 完成 | 四種安全告警及一種資訊提示 | [掃描計畫](../lab-notes/zap-passive-local3001.yaml)、[log](../evidence/command-logs/PL-015_zap-before.log)、[JSON](../evidence/scan-before/PL-013_zap-passive.json) |
| Semgrep 1.189.0 `p/default` | Git 追蹤的 `app`、`lib`、`components` 共 16 檔 | 210 條適用規則、0 筆發現、0 個解析錯誤 | [log](../evidence/command-logs/PL-012_semgrep-before.log)、[JSON](../evidence/scan-before/PL-012_semgrep.json) |
| `npm audit` | 當時的 `package-lock.json` | 全量 12 筆；排除 dev 後 3 筆 | [全量 JSON](../evidence/scan-before/PL-016_npm-audit.json)、[執行階段 JSON](../evidence/scan-before/PL-018_npm-audit-prod.json) |

初掃的首頁與公開 API 均回 HTTP 200。[首頁標頭](../evidence/baseline/PL-006_home.headers)無 CSP、anti-clickjacking 與 `nosniff`，且有 `X-Powered-By: Next.js`；[API 標頭](../evidence/baseline/PL-007_weather-api.headers)也無 `nosniff`。這些是實際回應確認的設定狀態，不是憑掃描器名稱直接推定漏洞。

## 四、告警判讀與實際修補

| ID／需求 | 修補前確認事項 | 修補與檔案 | 修補後判定 |
|---|---|---|---|
| F-01／R05 | 首頁缺 CSP；ZAP `10038` | `next.config.ts` 加入限制來源、禁止物件及嵌入的 CSP | 缺 CSP 告警消失；但 `unsafe-inline` 仍告警，**僅部分改善** |
| F-02／R05 | 首頁缺防嵌入標頭；ZAP `10020` | 加入 `X-Frame-Options: DENY` 與 CSP `frame-ancestors 'none'` | 原告警消失；尚未作跨瀏覽器嵌入利用測試 |
| F-03／R05 | 首頁有 `X-Powered-By: Next.js`；ZAP `10037` | `poweredByHeader: false` | 標頭已移除，原告警消失 |
| F-04／R05 | 首頁與 API 缺 `X-Content-Type-Options`；ZAP `10021` | 加入 `nosniff` | 兩路由標頭均出現，原告警消失 |
| F-05／R06 | 直接依賴 `next@16.3.5` 被列為受公告影響；未證實本站具備各公告利用條件 | `next` 與 `eslint-config-next` 精準升級至 16.5.1 | Next.js 直接依賴公告在當日重查消失，測試及建置通過 |
| F-06／R06 | `sharp@0.35.4`、`source-map-js@1.2.1` 位於執行階段依賴鏈且有公告 | 透過 Next.js 升級與不帶 `--force` 的 `npm audit fix` 更新 lockfile | 解析為 `sharp@0.35.6`、`source-map-js@1.3.0`；執行階段公告 3→0 |

ZAP `10109 Modern Web Application` 是資訊提示，並非待修補漏洞。Semgrep 沒有發現，因此本報告不虛構 SAST 修補項目。修補的完整檔案差異及與既有文件的區隔見[Diff 審查](../lab-notes/diff-review.md)與[原始 Diff](../evidence/verification/PL-029_security-change.diff)。Next.js CLI 因升級自動增補 `AGENTS.md` 提示，這是工具產物，不列為安全修補。

## 五、前後差異與視覺化

![安全檢查前後對照圖：標頭控制、ZAP 告警與 npm 公告](../evidence/visual-comparison/security-before-after.png)

*圖 1：由原始 ZAP 與 npm JSON 自動生成；[SVG 版本](../evidence/visual-comparison/security-before-after.svg)及[產圖程式](../lab-notes/render-comparison.py)可供檢查。橘色表示仍有 CSP 強度告警。*

| 網站回應 | 修補前開發模式 | 修補後同一開發模式 | 修補後正式模式 |
|---|---|---|---|
| 首頁/API 狀態 | 均 HTTP 200 | 均 HTTP 200 | 均 HTTP 200 |
| CSP | 無 | 有；`unsafe-eval`、腳本及樣式 `unsafe-inline` | 有；不含 `unsafe-eval`，仍有兩種 `unsafe-inline` |
| 防嵌入 | 無 | `DENY`、`frame-ancestors 'none'` | 同左 |
| MIME 保護 | 無 `nosniff` | 兩路由均有 `nosniff` | 同左 |
| 框架標頭 | 首頁暴露 `X-Powered-By: Next.js` | 已移除 | 已移除 |

對照所用原始檔：[修補前首頁標頭](../evidence/baseline/PL-006_home.headers)、[修補後開發模式首頁標頭](../evidence/scan-after/PL-026_home.headers)、[修補後正式模式首頁標頭](../evidence/verification/PL-039_production-home.headers)。修補前未留存與修補後同條件的完整網站截圖，故圖 1 以**可重現的 HTTP 回應及工具 JSON**呈現差異，不把即時天氣資料的數值變化當成修補效果。修補後瀏覽器實測可顯示 873 站、GIS 地圖、篩選控制與資料清單，且未見 error／warn console 訊息；這是該觀察時點的功能結果。

## 六、重掃結果與 CSP 剩餘風險

與初掃同樣的 ZAP 版本、兩個 GET 及被動規則重掃後，原本四種缺失告警均消失；開發模式新增三種 CSP 強度告警：`script-src unsafe-eval`、`script-src unsafe-inline`、`style-src unsafe-inline`。[開發模式 JSON](../evidence/scan-after/PL-028_zap-passive.json)保留全部結果。另在同一 3001 啟動正式建置補驗，[正式模式 JSON](../evidence/verification/PL-041_zap-production.json)只剩後兩種 `unsafe-inline`。兩個模式的結果分開報告，不能把正式模式數字當作初掃的同條件比較。

`unsafe-eval` 只在開發模式加入；正式模式的[實際標頭](../evidence/verification/PL-039_production-home.headers)已無此值。腳本 `unsafe-inline` 若要改成逐次 nonce，依 [Next.js CSP 指南](https://nextjs.org/docs/app/guides/content-security-policy)需讓目前靜態預產生的首頁改成動態渲染，連帶影響快取與效能；樣式 `unsafe-inline` 也需盤點 Next.js 與 Leaflet 的行內樣式並測試各地圖圖層。這些工作尚未完成，因此**不能宣稱 CSP 已完全修復，也不能宣稱存在已證實的 XSS 利用**。ZAP 的 [CSP 被動規則](https://www.zaproxy.org/docs/alerts/10055/)對允許值提出警示，詳見[人工判讀](../lab-notes/review.md)。

套件公告在 12 月 15 日同條件重查為全量 12→0、執行階段 3→0；Semgrep 前後均為 0。12 月 17 日整合時新出現一項 `semver` 開發依賴公告，更新鎖檔後再次 `npm audit` 為 0。這些都是當日快照，不保證之後沒有新公告，也不取代滲透測試。

## 七、指令執行過程與 logs 摘要

下表摘錄實際執行的關鍵命令；**完整 stdout／stderr、失敗及重試** 以 PL 編號保存在 `hw3-work/evidence/command-logs/`，逐步條件與判定見[process-log.md](../lab-notes/process-log.md)。`<HW3>` 在下列指令中表示本作業目錄的絕對路徑，原始紀錄保留實際輸出路徑。

| 階段／指令摘要 | 退出碼與重點 | 完整 log |
|---|---|---|
| `brew install --cask zap` → `brew update` → 重試安裝 | 1 → 0 → 0；舊套件資料誤標 ZAP cask 停用，更新後安裝 2.17.1 | [首次](../evidence/command-logs/PL-008_install-zap.log)、[更新](../evidence/command-logs/PL-009_brew-update.log)、[重試](../evidence/command-logs/PL-010_install-zap-retry.log) |
| `brew install semgrep` | 0；安裝 1.189.0，並更新六個 Homebrew 依賴 | [PL-011](../evidence/command-logs/PL-011_install-semgrep.log) |
| `semgrep scan --config p/default --metrics off --json ... app lib components` | 前後皆 0；16 檔、210 條規則、0 發現 | [初掃](../evidence/command-logs/PL-012_semgrep-before.log)、[重掃](../evidence/command-logs/PL-035_semgrep-after.log) |
| `ZAP.sh -cmd -host 127.0.0.1 -port 8091 -autorun <本機計畫>` | 前後皆 0；每次只請求首頁與 API，完成被動掃描 | [初掃](../evidence/command-logs/PL-015_zap-before.log)、[重掃](../evidence/command-logs/PL-028_zap-after.log)、[正式模式](../evidence/command-logs/PL-041_zap-production.log) |
| `npm audit --json`／`npm audit --omit=dev --json` | 初掃皆 1（有公告）；重掃皆 0，公告 12→0、3→0 | [初掃](../evidence/command-logs/PL-016_npm-audit-before.log)、[重掃](../evidence/command-logs/PL-036_npm-audit-after.log)、[執行階段重掃](../evidence/command-logs/PL-037_npm-audit-prod-after.log) |
| `npm install --save-exact next@16.5.1`、`npm install --save-dev --save-exact eslint-config-next@16.5.1`、`npm audit fix` | 全部 0；先更新直接依賴，再處理可安全修補的間接依賴 | [Next.js](../evidence/command-logs/PL-020_update-next.log)、[ESLint 設定](../evidence/command-logs/PL-021_update-eslint-config-next.log)、[間接依賴](../evidence/command-logs/PL-024_npm-audit-fix.log) |
| `npm test` → 指定 Node.js 24 後重試 | 1 → 0；Node.js 22 不支援此測試直接載入 `.ts`，Node.js 24 下 8/8 通過 | [首次](../evidence/command-logs/PL-030_npm-test.log)、[重試](../evidence/command-logs/PL-031_npm-test-node24.log) |
| `npm run lint`、`npx tsc --noEmit`、`npm run build` | 全部 0；正式建置成功 | [lint](../evidence/command-logs/PL-032_lint.log)、[型別](../evidence/command-logs/PL-033_typescript.log)、[建置](../evidence/command-logs/PL-034_build.log) |

修補前後的單次 `curl --noproxy '*' --max-redirs 0` 指令與輸出另見 [PL-006](../evidence/command-logs/PL-006_home-curl.log)、[PL-007](../evidence/command-logs/PL-007_weather-api-curl.log)、[PL-026](../evidence/command-logs/PL-026_home-curl.log)、[PL-027](../evidence/command-logs/PL-027_weather-api-curl.log)。ZAP 計畫首次因相對路徑解析失敗，使用絕對路徑重試；圖表首次因字型快取不可寫而重試，兩者也未從紀錄中刪去。

12 月 17 日 GitHub 整合的提交、指令、首次 Node 22 測試失敗、Node 24 重試、`semver` 公告修補、PR、Vercel 狀態見[PL-053 整合 log](../evidence/command-logs/PL-053_github-integration.log)及[過程紀錄](../lab-notes/process-log.md)。

## 八、功能驗收、限制與結論

修補後使用 Node.js 24.21.0，既有固定測試 **8/8 通過**，lint、TypeScript 型別檢查及 Next.js 正式建置均以退出碼 0 完成。開發與正式模式的首頁、公開 API 皆回 HTTP 200；正式模式瀏覽器可顯示 GIS 地圖及 873 筆測站資料。逐項預期、實際與證據見[驗收表](../lab-notes/test-evidence.md)。程式修補未更動 `/api/refresh` 授權邏輯、真實金鑰或 Neon 資料。

本次的限制是：只對兩個公開 GET 做低負載被動掃描，沒有 spider、active scan、利用測試、有效授權同步、外部站台掃描或完整 Git 歷史秘密掃描；修補前缺乏同條件完整頁面截圖；CSP 在正式模式仍有兩種 `unsafe-inline` 告警。`npm audit` 的 0 筆結果只代表當日公告查詢。`/api/refresh`、資料驗證與秘密管理主要採程式及既有測試審查，未對正式系統作端對端寫入。詳細秘密審查見[secret-management-review.md](../lab-notes/secret-management-review.md)。

12 月 17 日 [PR #8](https://github.com/iloveu-tw/0921_TW_weather_site/pull/8) 已合併，Vercel 對合併提交回報 Production `success`。本環境對 Preview 的瀏覽器與 HTTP 讀取逾時，因此沒有 Preview 畫面證據；本機建置／測試及 Vercel `Ready` 仍有保留。部署後重新載入 [Live Demo](https://taiwan-weather-site.vercel.app/)，瀏覽器顯示 873 個測站、GIS 地圖與資料清單，屬於基本功能觀察；**未對外部網站進行資安掃描**，也未對 Production 做完整功能回歸。正式網站狀態不得取代上述本機掃描證據。

**結論：** 本次完成了可追溯的本機安全改善：四種原始 ZAP 標頭／資訊揭露告警已消失、受公告影響的執行階段套件已更新且當日公告歸零、網站既有功能驗收通過。CSP 仍屬部分改善；若後續要求嚴格 CSP，需另行評估 nonce 或 hash 方案、靜態頁面改動及 Leaflet 樣式回歸。此報告不將尚未驗證的風險寫成已攻破或已完全消除。

### 主要證據與來源

- [全程指令與判定紀錄](../lab-notes/process-log.md)、[告警人工判讀](../lab-notes/review.md)、[修補差異審查](../lab-notes/diff-review.md)、[驗收證據](../lab-notes/test-evidence.md)。
- 原始 JSON：`evidence/scan-before/`、`evidence/scan-after/`、`evidence/verification/`；完整命令輸出：`evidence/command-logs/`。PDF 內嵌圖 1 與本報告摘要，原始 log 檔另隨作業目錄保存。
- 課堂文件：`AIIS_HW3.pdf`、`AIIS_Security_Whitepaper.pdf`、`20261207_上課錄音.txt`；與本網站的對照見專案根目錄 `HW3_完整執行計畫.md`。
- 網站原始碼 GitHub：[iloveu-tw/0921_TW_weather_site](https://github.com/iloveu-tw/0921_TW_weather_site)；[Live Demo Site](https://taiwan-weather-site.vercel.app/)（未執行資安掃描）；HW3 報告與證據 GitHub：[iloveu-tw/AIIS_HW3](https://github.com/iloveu-tw/AIIS_HW3)。
- [Next.js CSP 官方指南](https://nextjs.org/docs/app/guides/content-security-policy)、[ZAP CSP 告警說明](https://www.zaproxy.org/docs/alerts/10055/)、[ZAP 被動掃描說明](https://www.zaproxy.org/docs/desktop/start/features/pscan/)。
