# HW3 全程執行紀錄

> 自 2026-12-15 起，環境、工具、掃描、判讀、修補、重掃、驗收、報告及 GitHub 備份均按發生順序追加紀錄。此檔區分實際執行、規劃與待執行事項；詳細原始輸出另存 `../evidence/`。

## 紀錄欄位

每一步記錄：步驟 ID、開始與結束時間、階段、目的、工作目錄、版本與執行模式、工具版本、實際指令（秘密以占位符表示）或 GUI 操作、目標範圍、預期、實際、退出碼、stdout／stderr 完整 log 路徑、2–4 句重點摘要、判定與理由、下一步。修補項目另以 `F-xx` 編號追溯至前後畫面、程式差異、重掃及測試。遇到失敗也保留原始 log，後續重試另建一筆紀錄，不覆寫前次證據。

可分享的完整 log 放在 `../evidence/command-logs/`；含秘密或個資的原始 log 放在 Git 忽略的 `../evidence/raw-local/`，並建立遮蔽後副本。最終報告摘錄實際指令、退出碼、關鍵輸出、發現／修補 ID 與 log 連結，不把摘要當成全部原始證據。

## PL-001｜確認本機天氣網站上線

- 日期：2026-12-15（Asia/Taipei；精確時刻未另存）
- 階段：開始實作前的服務確認；**尚未執行資安掃描**。
- 標的：`/Users/summer/NCHU_project/AIIS_L03/taiwan-weather-site`，`http://127.0.0.1:3001`。
- 初始狀態：3001 未監聽；首頁與 `/api/weather` 連線失敗，HTTP 000。
- 動作：在上述專案執行 `npm run dev -- -p 3001`；Next.js 16.3.5 顯示 Ready，執行模式為開發模式。
- 實際結果：`GET /` 回 HTTP 200；`GET /api/weather` 回 HTTP 200。
- 判定：本機網站已 on air；HTTP 200 不代表安全要求通過。
- 證據：[2026-12-15 服務狀態紀錄](../evidence/baseline/2026-12-15_localhost-3001_status.txt)。
- 下一步：等待使用者確認完整流程後，才開始工具準備與安全基準紀錄。

## PL-002｜納入課堂報告補充要求

- 日期：2026-12-15（Asia/Taipei）。
- 階段：規劃更新；**尚未安裝工具、掃描或修改網站**。
- 來源：使用者轉述老師於前一日提醒，報告需說明修補哪些漏洞，並建議以視覺方式呈現網站前後差異。
- 動作：在 `HW3_完整執行計畫.md` 加入逐步紀錄、`F-xx` 修補追溯、同條件網站截圖與前後比較表的要求；建立本紀錄檔。
- 判定：報告的「漏洞」聲明須以實際判讀支持；若修補不改變畫面，使用 HTTP 回應、標頭、測試或程式差異呈現實際改善。
- 下一步：流程待使用者確認。

## PL-003｜補充指令與 log 留存要求

- 日期：2026-12-15（Asia/Taipei）。
- 階段：規劃更新；尚未執行掃描或修補。
- 來源：使用者要求保留掃描、修正等指令執行過程與 logs，並在最終報告摘要重點。
- 動作：在完整計畫與本紀錄中加入實際指令、時間、退出碼、完整 stdout／stderr、失敗與重試紀錄、敏感資訊遮蔽及報告引用規則。
- 判定：往後每個工具操作都有可查的原始紀錄與報告摘要；實際 log 須在執行後建立，不預填結果。
- 下一步：流程待使用者確認。

## PL-004｜複核本機 3001 服務狀態

- 日期：2026-12-15（Asia/Taipei；精確時刻未另存）。
- 階段：環境複核；未執行安全掃描。
- 工作目錄：`AIIS_HW3`。
- 指令與結果：沙箱內 `curl --silent --output /dev/null --write-out 'GET / HTTP %{http_code}\n' --max-time 8 http://127.0.0.1:3001/` 回 HTTP 000、退出碼 7；`lsof -nP -iTCP:3001 -sTCP:LISTEN` 顯示 Node PID 60662 正在監聽；經本機網路權限執行相同的單次 GET（逾時 10 秒）回 HTTP 200、退出碼 0。
- 摘要：最初的 HTTP 000 是執行環境的連線限制，不能據此認定服務已停止；以可連線的本機檢查確認網站仍在 3001 上線。
- 證據：[PL-004 完整指令輸出](../evidence/baseline/2026-12-15_localhost-3001_recheck.txt)。
- 下一步：等待使用者確認流程，才開始掃描及修補。

## PL-005～PL-007｜建立掃描前環境與 HTTP 基準

- 日期：2026-12-15 08:45 左右（Asia/Taipei）；階段：Baseline；工作目錄：`AIIS_HW3`；網站版本：`codex/p1-06-staging` / `6f532b8f0d4215a522e47fd3ae88f051bd734e10`，Next.js 16.3.5 開發模式。
- PL-005 指令：`date '+%Y-%m-%d %H:%M:%S %Z'`、`pwd`、`git -C /Users/summer/NCHU_project/AIIS_L03/taiwan-weather-site branch --show-current`、`git -C /Users/summer/NCHU_project/AIIS_L03/taiwan-weather-site rev-parse HEAD`、`git -C /Users/summer/NCHU_project/AIIS_L03/taiwan-weather-site status --short`、`node --version`、`npm --version`。退出碼 0；[完整輸出](../evidence/command-logs/PL-005_baseline-environment.log)。
- PL-006 指令：`curl --noproxy '*' --silent --show-error --max-time 15 --max-redirs 0 --dump-header hw3-work/evidence/baseline/PL-006_home.headers --output /dev/null --write-out 'GET / HTTP %{http_code}\n' http://127.0.0.1:3001/`。退出碼 0；[完整指令輸出](../evidence/command-logs/PL-006_home-curl.log)、[標頭](../evidence/baseline/PL-006_home.headers)。
- PL-007 指令：`curl --noproxy '*' --silent --show-error --max-time 15 --max-redirs 0 --dump-header hw3-work/evidence/baseline/PL-007_weather-api.headers --output /dev/null --write-out 'GET /api/weather HTTP %{http_code}\n' http://127.0.0.1:3001/api/weather`。退出碼 0；[完整指令輸出](../evidence/command-logs/PL-007_weather-api-curl.log)、[標頭](../evidence/baseline/PL-007_weather-api.headers)。
- 摘要：首頁與公開氣象 API 都回 HTTP 200。原網站工作樹已有一份修改與三份未追蹤文件，均非本次產生；詳見 [範圍與版本](scope.md)。首頁標頭出現 `X-Powered-By: Next.js`，先作候選觀察，須結合工具與實際風險判讀。
- 下一步：完成工具安裝與安全需求後，才進行初掃。

## PL-008～PL-011｜macOS 工具準備

- 日期：2026-12-15（Asia/Taipei）；階段：工具準備；工作目錄：`AIIS_HW3`。
- PL-008 指令：`HOMEBREW_NO_AUTO_UPDATE=1 brew install --cask zap`；退出碼 1。本機舊 Homebrew 套件資料將 ZAP cask 視為 Gatekeeper 停用；[完整 log](../evidence/command-logs/PL-008_install-zap.log)。未繞過 Gatekeeper。
- PL-009 指令：`HOMEBREW_NO_INSTALL_CLEANUP=1 brew update`；退出碼 0；[完整 log](../evidence/command-logs/PL-009_brew-update.log)。更新後 `brew info --cask zap` 顯示 2.17.1、可安裝。未更新其他已裝套件。
- PL-010 指令：`HOMEBREW_NO_AUTO_UPDATE=1 HOMEBREW_NO_INSTALL_CLEANUP=1 brew install --cask zap`；退出碼 0；[完整 log](../evidence/command-logs/PL-010_install-zap-retry.log)。ZAP.app 安裝於 `/Applications/ZAP.app`。
- PL-011 指令：`HOMEBREW_NO_AUTO_UPDATE=1 HOMEBREW_NO_INSTALL_CLEANUP=1 brew install semgrep`；退出碼 0；[完整 log](../evidence/command-logs/PL-011_install-semgrep.log)。安裝 Semgrep 1.189.0，同時 Homebrew 更新了六個相依套件（見原始 log）。首次在受限沙箱執行 `semgrep --version` 因無權建立 `~/.semgrep` 失敗、退出碼 1；[重現 log](../evidence/command-logs/PL-011a_semgrep-version-sandbox.log)。經本機權限確認版本 1.189.0 後，才執行靜態分析。
- 摘要：初次安裝失敗與更新重試均保留，報告將列為工具準備過程，不誤稱安全掃描結果。

## PL-012｜Semgrep 靜態初掃

- 日期：2026-12-15 08:50（Asia/Taipei）；工作目錄：`taiwan-weather-site`；網站 HEAD：`6f532b8`。
- 指令：`semgrep scan --config p/default --metrics off --json --output <HW3>/hw3-work/evidence/scan-before/PL-012_semgrep.json app lib components`。`<HW3>` 代表本倉庫的絕對路徑。退出碼 0；[完整執行 log](../evidence/command-logs/PL-012_semgrep-before.log)、[JSON](../evidence/scan-before/PL-012_semgrep.json)。
- 摘要：16 個 Git 追蹤的程式檔、210 條適用規則，0 筆發現、0 個解析錯誤。規則集為執行當日的社群 `p/default`；掃描結果不能證明所有弱點不存在。

## PL-013～PL-015｜ZAP 計畫檢查與被動初掃

- 日期：2026-12-15（Asia/Taipei）；工作目錄：`AIIS_HW3`；工具：ZAP 2.17.1／Java 17.0.21.1。
- PL-013 指令：`/Applications/ZAP.app/Contents/MacOS/ZAP.sh -cmd -host 127.0.0.1 -port 8091 -autocheck hw3-work/lab-notes/zap-passive-local3001.yaml`；退出碼 1。ZAP 將相對路徑誤從其安裝目錄解析，找不到 YAML；[完整 log](../evidence/command-logs/PL-013_zap-plan-check.log)。未發出目標請求。
- PL-014 指令：與 PL-013 相同，但 `-autocheck` 後改用該 YAML 的絕對路徑；退出碼 0；[完整 log](../evidence/command-logs/PL-014_zap-plan-check-absolute.log)。
- PL-015 指令：`/Applications/ZAP.app/Contents/MacOS/ZAP.sh -cmd -host 127.0.0.1 -port 8091 -autorun <HW3>/hw3-work/lab-notes/zap-passive-local3001.yaml`；退出碼 0；[完整 log](../evidence/command-logs/PL-015_zap-before.log)、[掃描計畫](zap-passive-local3001.yaml)、[原始 JSON](../evidence/scan-before/PL-013_zap-passive.json)。
- 摘要：只發出 `GET /` 和 `GET /api/weather`，等待被動掃描佇列完成，無 spider／activeScan。原始報告只有 `http://127.0.0.1:3001` 一個 site；4 種安全告警、1 種資訊提示。逐項判讀見 [review.md](review.md)。

## PL-016～PL-018｜npm 公告與依賴鏈初查

- 日期：2026-12-15 08:52–08:53（Asia/Taipei）；工作目錄：`taiwan-weather-site`。
- PL-016 指令：`npm audit --json`；退出碼 1（存在公告）；[stderr 與時間／退出碼](../evidence/command-logs/PL-016_npm-audit-before.log)、[完整 JSON](../evidence/scan-before/PL-016_npm-audit.json)。全部相依套件合計 12 筆：critical 2、high 3、moderate 7。
- PL-017 指令：`npm ls next eslint-config-next sharp source-map-js zod cross-spawn --depth=2 --json`；退出碼 0；[完整 JSON](../evidence/scan-before/PL-017_dependency-tree.json)、[stderr](../evidence/command-logs/PL-017_dependency-tree.log)。確認 `next@16.3.5` 直接依賴，`sharp@0.35.4` 和 `source-map-js@1.2.1` 位於 Next 依賴鏈。
- PL-018 指令：`npm audit --omit=dev --json`；退出碼 1（存在公告）；[stderr 與時間／退出碼](../evidence/command-logs/PL-018_npm-audit-prod.log)、[完整 JSON](../evidence/scan-before/PL-018_npm-audit-prod.json)。排除 dev 後 3 筆：critical 1、high 2。
- 摘要：公告查詢連到 npm 登錄服務，但沒有掃描外部站台。受影響套件版本已確認，各公告路徑對本站是否可利用尚未驗證；逐項判讀與最小修補方向見 [review.md](review.md)。

## PL-019～PL-024｜建立分支與修補套件版本

- 日期：2026-12-15（Asia/Taipei）；工作目錄：`taiwan-weather-site`。`npm view next@16.5.1 version`、`npm view eslint-config-next@16.5.1 version` 均回 `16.5.1`、退出碼 0；此核對的原始終端輸出未另存為檔案，故不列為報告的主要證據。
- 指令：`git switch -c codex/hw3-security`；退出碼 0；原先的未提交文件仍在工作樹，沒有改動或納入 HW3 修補。接著以 Ctrl-C 停止舊開發伺服器以更新套件。
- PL-020：`npm install --save-exact next@16.5.1`，退出碼 0；[完整 log](../evidence/command-logs/PL-020_update-next.log)。
- PL-021：`npm install --save-dev --save-exact eslint-config-next@16.5.1`，退出碼 0；[完整 log](../evidence/command-logs/PL-021_update-eslint-config-next.log)。
- PL-022／PL-023：`npm audit --json` 與 `npm audit --omit=dev --json` 的中途核對，均退出碼 1；[全量 JSON](../evidence/verification/PL-022_npm-audit-interim.json)、[執行階段 JSON](../evidence/verification/PL-023_npm-audit-prod-interim.json)、[stderr](../evidence/command-logs/PL-022_npm-audit-interim.log)、[stderr](../evidence/command-logs/PL-023_npm-audit-prod-interim.log)。全量 10 筆、執行階段 1 筆（`source-map-js`）。
- PL-024：`npm audit fix`（不加 `--force`），退出碼 0；[完整 log](../evidence/command-logs/PL-024_npm-audit-fix.log)。更新 18 個間接套件、最後回報 0 筆公告。
- 摘要：直接依賴 Next.js 與對應 ESLint 設定精準升至 16.5.1；間接依賴以 npm 非強制修補更新。未執行 `audit fix --force`，也未修改既有未提交文件。

## PL-025～PL-029｜安全標頭、同條件重掃與差異

- 日期：2026-12-15（Asia/Taipei）；網站分支：`codex/hw3-security`。
- 修改 `next.config.ts`：關閉 `poweredByHeader`，加入 CSP、`X-Frame-Options: DENY`、`X-Content-Type-Options: nosniff`；CSP 限制框架、物件與資源來源，開發模式容許 `unsafe-eval`。實際修改見[精準 Diff](../evidence/verification/PL-029_security-change.diff)。
- PL-025：`npm run dev -- -p 3001` 重新啟動，Next.js 16.5.1 Ready；[完整伺服器 log](../evidence/command-logs/PL-025_restart-local3001.log)。
- PL-026／PL-027：以與初掃相同的 `curl --noproxy '*' --max-redirs 0` 對 `GET /`、`GET /api/weather` 各執行一次；退出碼均 0、HTTP 200；[首頁標頭](../evidence/scan-after/PL-026_home.headers)、[API 標頭](../evidence/scan-after/PL-027_weather-api.headers)、[首頁指令 log](../evidence/command-logs/PL-026_home-curl.log)、[API 指令 log](../evidence/command-logs/PL-027_weather-api-curl.log)。第一次並行工具呼叫的首頁命令因工作目錄拼字錯誤未啟動程序，隨即以正確目錄重試；沒有產生網站請求或檔案。
- PL-028：`ZAP.sh -cmd -host 127.0.0.1 -port 8091 -autorun <HW3>/hw3-work/lab-notes/zap-passive-local3001-after.yaml`；退出碼 0；[完整 log](../evidence/command-logs/PL-028_zap-after.log)、[JSON](../evidence/scan-after/PL-028_zap-passive.json)。兩份計畫只有報告輸出路徑與檔名不同；原先 4 種缺失告警消失，但新增 3 種 CSP 強度告警（開發模式的 `unsafe-eval`、腳本與樣式 `unsafe-inline`）。
- PL-029：`git diff -- AGENTS.md next.config.ts package.json package-lock.json` 與 `git diff --check`；退出碼 0；[完整 Diff](../evidence/verification/PL-029_security-change.diff)、[摘要](../evidence/command-logs/PL-029_diff-summary.log)。`AGENTS.md` 的變化是升級後 Next CLI 自動加入提示，非手動修補內容；既有 `PRE_LIVE_OPTIMIZATION_PLAN.md` 修改未列入本次 Diff。

## PL-030～PL-037｜功能與安全回歸

- 日期：2026-12-15（Asia/Taipei）；工作目錄：`taiwan-weather-site`。
- PL-030：`npm test` 退出碼 1；當時 PATH 選到 Node 22.16.0，無法載入測試使用的 `.ts` 模組；[完整失敗 log](../evidence/command-logs/PL-030_npm-test.log)。
- PL-031：`PATH=/Users/summer/.nvm/versions/node/v24.21.0/bin:$PATH npm test` 退出碼 0，8/8 通過；[完整 log](../evidence/command-logs/PL-031_npm-test-node24.log)。`MODULE_TYPELESS_PACKAGE_JSON` 警告保留，未為此改動套件型態。
- PL-032：相同 Node 24 PATH 下 `npm run lint`，退出碼 0；[完整 log](../evidence/command-logs/PL-032_lint.log)。
- PL-033：相同 Node 24 PATH 下 `npx tsc --noEmit`，退出碼 0；[完整 log](../evidence/command-logs/PL-033_typescript.log)。
- PL-034：停止開發伺服器後，以相同 Node 24 PATH 執行 `npm run build`，退出碼 0；[完整 log](../evidence/command-logs/PL-034_build.log)。
- PL-035：與初掃相同的 `semgrep scan --config p/default --metrics off --json --output <HW3>/hw3-work/evidence/scan-after/PL-035_semgrep.json app lib components`，退出碼 0、16 檔／210 適用規則／0 發現；[完整 log](../evidence/command-logs/PL-035_semgrep-after.log)、[JSON](../evidence/scan-after/PL-035_semgrep.json)。
- PL-036／PL-037：`npm audit --json` 與 `npm audit --omit=dev --json`，退出碼均 0、公告均 0 筆；[全量 JSON](../evidence/scan-after/PL-036_npm-audit.json)、[執行階段 JSON](../evidence/scan-after/PL-037_npm-audit-prod.json)、[全量 log](../evidence/command-logs/PL-036_npm-audit-after.log)、[執行階段 log](../evidence/command-logs/PL-037_npm-audit-prod-after.log)。
- 摘要：第一次測試失敗是執行 Node 版本差異，重試與其他驗證結果均通過；npm 公告清零只代表當日公告查詢，不代表沒有其他弱點。

## PL-038～PL-044｜正式模式補驗與前後圖表

- 日期：2026-12-15（Asia/Taipei）。
- PL-038：`PATH=/Users/summer/.nvm/versions/node/v24.21.0/bin:$PATH npm run start -- -p 3001`；Next.js 16.5.1 正式建置在本機 3001 Ready；[伺服器 log](../evidence/command-logs/PL-038_production-smoke-server.log)。
- PL-039／PL-040：本機首頁及公開 API GET 均 HTTP 200；正式模式 CSP 不含 `unsafe-eval`；[首頁標頭](../evidence/verification/PL-039_production-home.headers)、[API 標頭](../evidence/verification/PL-040_production-api.headers)、[首頁 log](../evidence/command-logs/PL-039_production-home-curl.log)、[API log](../evidence/command-logs/PL-040_production-api-curl.log)。
- 瀏覽器檢查：`http://localhost:3001/` 顯示 873 站、GIS 地圖與資料清單，未見瀏覽器 error／warn console 訊息。修補前只有載入中的畫面觀察，沒有同條件的完整頁面截圖；因此報告不聲稱有可比較的前後網站截圖。
- PL-041：相同兩個 GET 的 ZAP 被動計畫，在正式模式補驗；退出碼 0；[計畫](zap-passive-local3001-production.yaml)、[完整 log](../evidence/command-logs/PL-041_zap-production.log)、[JSON](../evidence/verification/PL-041_zap-production.json)。仍有腳本與樣式的 `unsafe-inline` 兩種 CSP 強度告警，列為殘餘風險。
- PL-042：`python3 hw3-work/lab-notes/render-comparison.py` 初次失敗，退出碼 134，原因是字型快取路徑不可寫；[完整 log](../evidence/command-logs/PL-042_render-comparison.log)。
- PL-043／PL-044：以 `MPLBACKEND=Agg MPLCONFIGDIR=/private/tmp/hw3-mpl-cache XDG_CACHE_HOME=/private/tmp/hw3-cache` 重試及修正圖表標題，退出碼 0；[重試 log](../evidence/command-logs/PL-043_render-comparison-retry.log)、[最終 log](../evidence/command-logs/PL-044_render-comparison-final.log)、[產圖程式](render-comparison.py)、[PNG 圖](../evidence/visual-comparison/security-before-after.png)、[SVG 圖](../evidence/visual-comparison/security-before-after.svg)。圖表由原始 JSON 的告警／公告數生成，不以 0 筆公告宣稱安全無虞。

## PL-045｜釐清 CSP 三項強度告警

- 日期：2026-12-15（Asia/Taipei）；階段：重掃人工判讀；未再修改網站或執行額外掃描。
- 輸入：[開發模式 ZAP](../evidence/scan-after/PL-028_zap-passive.json)、[正式模式 ZAP](../evidence/verification/PL-041_zap-production.json)、[正式標頭](../evidence/verification/PL-039_production-home.headers)、[build log](../evidence/command-logs/PL-034_build.log)、Next.js 與 ZAP 官方 CSP 文件。
- 摘要：三項告警是目前 CSP 允許值的強度問題；`unsafe-eval` 僅開發模式出現，正式模式仍有腳本及樣式 `unsafe-inline`。嚴格化可行，但 nonce 會要求動態渲染；GIS 行內樣式需先盤點與回歸驗證。詳見 [review.md](review.md)。
- 判定：CSP 部分改善、殘餘風險仍在；不稱三項「無法修復」或「已完全修復」。

## PL-046～PL-048｜最終報告、作業區圖片與 PDF 驗證

- 日期：2026-12-15（Asia/Taipei）；工作目錄：`AIIS_HW3`；不新增網站掃描或修補。
- PL-046：`python3 hw3-work/lab-notes/render-submission-card.py`；退出碼 0。從已保存的 ZAP／npm JSON 產生 16:9 繁體中文[作業區圖片](../submission/HW3_作業區說明圖.png)，並人工檢視標籤與數值；[程式](render-submission-card.py)、[執行 log](../evidence/command-logs/PL-046_render-submission-card.log)。
- 撰寫[完整 Markdown 報告](../submission/final-security-report.md)與[作業區結論摘要](../submission/結論核心摘要_作業區貼文.md)。報告包含修補項目、前後比較、指令及 log 摘要、CSP 剩餘風險與驗收限制；最終 PDF 內嵌前後對照圖，作業區摘要圖片另附 PNG。
- PDF 轉換原擬使用 WeasyPrint；在受限環境的 `uv venv` 首次因預設快取無寫入權而失敗，指定暫存快取後可建立 `.venv`，但 PyPI DNS 受限，無法安裝套件。[兩次嘗試的指令、退出碼與錯誤摘要](../evidence/command-logs/PL-047a_pdf-tool-attempts.log)已保存。改用本機既有 Mistune 3 與 PyMuPDF 1.26.3，未修改網站依賴；`python3 hw3-work/lab-notes/render-report-pdf.py` 退出碼 0，產生 5 頁[PDF](../submission/final-security-report.pdf)。[產製程式](render-report-pdf.py)、[執行 log](../evidence/command-logs/PL-047_render-report-pdf.log)。
- PL-048：檢查 Markdown 的 57 個相對連結均可解析；PDF 共 5 頁、含兩個圖片資源，關鍵文字可抽取，無殘留 Markdown 粗體符號；`git diff --check` 退出碼 0。以 Poppler `pdftoppm` 轉出各頁供目視檢查，修正最後一節跨頁起點；[驗證 log](../evidence/command-logs/PL-048_submission-validation.log)。
- 本機 3001 連線驗證：受限沙箱內 `curl` 退出碼 7，但 `lsof` 顯示 Node PID 77529 正在 LISTEN；經核准在沙箱外對 `127.0.0.1:3001` 唯讀 `GET /`，退出碼 0、HTTP 200，使用者亦確認瀏覽器可連線。前者是沙箱網路限制，不是網站停機。

## PL-049｜GitHub 備份核對

- 日期：2026-12-15（Asia/Taipei）；倉庫：`AIIS_HW3` 的 `main`。先以檔案清單及常見秘密格式檢查擬上傳內容，未將無關的 `Step prompt example.pdf` 加入暫存區。
- `git add .gitignore README.md HW3_完整執行計畫.md hw3-work`：只暫存本次計畫更新、報告、圖片、程式、原始證據與紀錄。原始 HTTP 標頭、工具 logs 與 SVG 本身含 CRLF 或尾端空白，`git diff --cached --check` 對這些原始證據回報空白格式；為保留原始性未改寫。另對手寫 Markdown 與程式做範圍內檢查，退出碼 0。
- `git commit -m 'Add HW3 local security report and evidence'`：退出碼 0；產生 `723b2cbc997031069c069313a327a724cae27e8b`，90 個檔案納入提交。
- `git push origin main`：退出碼 0；遠端由 `7e8f7a2` 更新至 `723b2cb`。`git ls-remote origin refs/heads/main` 退出碼 0，回傳完整 commit `723b2cbc997031069c069313a327a724cae27e8b`。
- 本段備份核對後補充的交件清單與過程紀錄，將再以後續 commit 備份；遠端最新 commit 以實際二次核對為準。

## PL-050｜補入網站 GitHub 與 Live Demo 連結

- 日期：2026-12-15（Asia/Taipei）；根據使用者補充，以本機天氣網站倉庫 `git remote -v` 核對原始碼網址為 `https://github.com/iloveu-tw/0921_TW_weather_site.git`，報告改用可瀏覽的 GitHub 頁面連結。Live Demo Site 為使用者提供的 `https://taiwan-weather-site.vercel.app/`。
- 在[完整報告](../submission/final-security-report.md)、[作業區摘要](../submission/結論核心摘要_作業區貼文.md)及 README 加入兩個連結，並明示 **Live Demo 未掃描、唯一動態掃描標的仍為本機 `localhost:3001`**。網站修補分支仍在本機未提交，沒有宣稱原始碼倉庫已包含修補。
- 再執行 `python3 hw3-work/lab-notes/render-report-pdf.py`，產出 5 頁 PDF；核對 58 個 Markdown 相對連結均存在、PDF 內嵌前後對照圖、兩個外部連結可點擊且 PDF 可抽取「唯一動態掃描標的」及「未對其執行掃描或驗證」文字；[執行與驗證 log](../evidence/command-logs/PL-050_report-links-validation.log)。另以 Poppler 檢視首頁排版。

## PL-051｜archify 互動式專案流程圖

- 日期：2026-12-15（Asia/Taipei）；階段：流程視覺化。從本紀錄及[最終報告](../submission/final-security-report.md)整理本機作業流程；[JSON 規格](hw3-project-workflow.archify.json)採 workflow schema v2、繁體中文圖面、五個引導章節與每節核心說明。圖面唯一動態掃描標的仍是 `localhost:3001`，Live Demo 只列未掃描的參考網址。
- 首版依九個主流程節點製作；`node bin/archify.mjs validate workflow <規格> --quality showcase --json` 因主路徑向左折返而退出碼 1。改成縱向後，9/9 artifact checks、0 組成錯誤與 0 警告；首次 `visual-check` 在受限沙箱的 Chrome 因 SIGABRT 失敗，沙箱外重試則量到五泳道造成桌面頁面溢出。
- 精簡相鄰步驟後，最終圖面為八節點、兩泳道、五個可切換章節，保留獨立的 CSP 剩餘風險節點。最終 `validate` 退出碼 0，9/9 showcase checks、0 錯誤與 0 警告；`deliver` 退出碼 0，產生[獨立 HTML](../submission/HW3_專案流程圖.html)。規格 SHA-256：`b6f58d0680044aeca083e36dce9ebb11d53289bd18cdd89370d3b683c0779111`；HTML SHA-256：`064a5842d54484c98bf40f3feb745917d6051fc4fb99ff7ebbe44484b36d1e8f`。
- 最終 `visual-check` 在本機 Chrome 退出碼 0；1440×900、1600×1000、1920×1080、2048×1320 均無水平或垂直溢出，明／暗主題共四張截圖已產生；[JSON 回執](../evidence/command-logs/PL-051_archify-visual-check.json)、[最後一次驗證回執](../evidence/command-logs/PL-051_archify-final-validate.json)及[檢視頁](../submission/HW3_專案流程圖.visual-check.html)可核對。人工檢視截圖，節點、箭頭、章節列及結論卡未見重疊；規格與 HTML 雜湊也和交付回執一致。
- 直接透過電腦操作工具開啟本機 `file://` HTML 時，瀏覽器安全政策禁止該協定及任何替代繞過，因此未能實際點擊輪播按鈕；五個章節標籤顯示於 HTML 首屏，核心說明已寫入規格，互動手感仍待使用者開啟檔案檢視。archify 內建 Viewer UI 與 HTML 語系對繁體中文採英文 fallback，圖面文字仍為繁體中文。

## PL-052｜單一路徑修正與作業區 PNG

- 日期：2026-12-15（Asia/Taipei）；使用者指出上一版上下兩條泳道看起來像兩張圖。將相鄰的「初掃／判讀」併成一節，將 CSP 兩項剩餘告警放在驗收節點與下方結論卡；主圖改成單一路徑六節點，保留五個引導章節與各節核心說明。舊版驗證回執作為修正歷史保留，交件以本段版本為準。
- [最終 JSON 規格](hw3-project-workflow.archify.json)再次通過 `validate workflow ... --quality showcase --json`，9/9 artifact checks、0 錯誤及 0 警告；[最終驗證回執](../evidence/command-logs/PL-052_archify-final-validate.json)。`deliver` 退出碼 0，重建[單一路徑 HTML](../submission/HW3_專案流程圖.html)。規格 SHA-256：`c4d3ae4b2b8539b97d390954f1df87939c3aa4a577836132073c1dec196521af`；HTML SHA-256：`1b5043320a80e33467519eb90bc91863afd1d06f45faa103f0fc8451614da52e`。
- 本機 Chrome 的 `visual-check` 退出碼 0；1440×900、1600×1000、1920×1080、2048×1320 四種尺寸均無頁面溢出，明暗主題截圖與 HTML 雜湊相符；[最新版回執](../evidence/command-logs/PL-052_archify-visual-check.json)。目視確認主流程只有一條橫向路徑；在大螢幕仍可見較多下方留白，因 archify 的兩輪修正上限而保留此限制。
- 將最新版 1440×900 明色模式的自動瀏覽器截圖複製為[作業區 PNG](../submission/HW3_專案流程圖_作業區.png)，原始像素與[檢查截圖](../submission/HW3_專案流程圖.visual-check.1440x900.light.png)完全相同，並非另繪的流程。該 PNG 包含操作列與結論卡，作為可直接貼作業區的靜態預覽；HTML 才提供章節輪播。

## PL-053｜安全修補整合、GitHub 合併與 Vercel 狀態

- 日期：2026-12-17（Asia/Taipei）。先確認原 `codex/hw3-security` 已推送為 `d391345`。因其基底與最新 `main` 分歧，建立隔離 worktree，從 `origin/main` 的 `a9b4594` 套用安全修補；與 `main` 相比僅變更 `next.config.ts`、`package.json`、`package-lock.json`，保留原工作目錄的未提交文件。
- `npm ci` 新發現 `semver` 傳遞開發依賴一項中等風險公告；`npm audit fix --package-lock-only` 將受影響的 6.3.1／7.8.5 更新為 6.3.2／7.8.6，當日 `npm audit` 回報 0 筆。系統 Node 22 跑 `.ts` 測試首次失敗；改用 Node 24 後 8/8 通過，ESLint、TypeScript 與正式建置均通過。
- 推送 `codex/hw3-security-main`，建立 [PR #8](https://github.com/iloveu-tw/0921_TW_weather_site/pull/8)；Vercel Preview 狀態為 `Ready`。本環境無法取得 Preview 瀏覽器畫面，HTTP 讀取亦逾時，故不宣稱已人工驗證 Preview 畫面。使用者明確同意合併後，PR #8 合併至 `main`，提交為 `29576b7f6d30b1ce69b78edd6ff7dd8f654470e1`；Vercel 對此提交的 Production 狀態由 `pending` 變為 `success`。
- 以上指令、退出碼、失敗與重試摘要見[PL-053 完整整合 log](../evidence/command-logs/PL-053_github-integration.log)。部署後 Live Demo 於瀏覽器重新載入，顯示 873 個測站、GIS 地圖與資料清單，屬基本功能觀察；外部站台未做資安掃描或完整回歸，本機 `localhost:3001` 仍是唯一動態安全掃描標的。

## PL-054｜報告與 PDF 更新

- 日期：2026-12-17（Asia/Taipei）。修正原報告中「網站修補尚未推送」的舊狀態，補入 PR #8、合併提交、Vercel 狀態與 `semver` 新公告修補，保留 12 月 15 日本機掃描數據的原始時間脈絡。
- `python3 hw3-work/lab-notes/render-report-pdf.py` 退出碼 0；PDF 仍為 5 頁，內嵌前後比較圖。讀回檢查 61 個 Markdown 相對連結均存在，PDF 可抽取 PR、`semver` 與 Production 內容；`git diff --check` 退出碼 0。詳見[PL-054 log](../evidence/command-logs/PL-054_report-refresh.log)。
