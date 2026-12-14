# AIIS HW3｜天氣網站安全掃描與修補完整執行計畫

> 狀態：2026-12-13 規劃版。此文件整合課堂投影片、Whitepaper、上課錄音、[Gemini Notebook 的 Lab 總表](./aiis-hw3-labs-table.md)與本次專案決策；尚未代表工具已安裝、掃描已執行或弱點已確認。

## 1. 作業目標與成功標準

以既有 HW1 天氣網站 `taiwan-weather-site` 完成一次可追溯的安全改善：**確認網站與需求 → 本機掃描 → 判讀發現 → 最小修補 → 同條件重掃 → 功能驗收 → 撰寫報告 → GitHub 備份**。老師在 2026-12-07 上課錄音中強調，重點是實際理解並走過掃描、改善和確認的過程；Whitepaper 要求把需求、差異、測試與結論連成證據鏈。

本作業成功時，報告中的每項「已修補」都能指出原始證據、修補位置、前後差異、重掃結果與功能驗收結果。沒有證據的告警標為待確認；未執行的工作標為待執行或 HOLD。網站仍可正常提供天氣資料。作業成果存入使用者建立的 [AIIS_HW3 GitHub 倉庫](https://github.com/iloveu-tw/AIIS_HW3)，並核對遠端內容。

## 2. 來源交叉核對與採用決策

| 來源 | 與 HW3 直接相關的內容 | 本計畫的採用方式 |
|---|---|---|
| `iLearning_AIIS_HW3.png` | HW1 網站、弱點掃描（「Kali-C package」）、修補報告 | 作業三階段主軸；工具確切名稱仍待確認 |
| `AIIS_HW3.pdf`，投影片 13–18、26–28 | 錯誤資訊最小化、CWA 秘密管理、SAST 判讀、Agent 審查、SCAN／PROPOSE／FIX／RE-SCAN／VERIFY、證據追溯與交付規準 | 作為安全需求、實作閉環與報告檢查項目 |
| `AIIS_Security_Whitepaper.pdf`，第 4–5、9–15、17–18 頁 | 教學系統架構、合成資料與需求契約、錯誤處理、秘密管理、SAST、測試結果分類與可重現性 | 採用方法與驗收格式；不將教學示例當成本網站的既有實作或實測結果 |
| `aiis-hw3-labs-table.md` | Gemini Notebook 按投影片整理 Lab 01–18 與第 28–30 頁的輸入、步驟、產出及邊界 | 作為 Lab 索引；對關鍵架構、案例與限制回查原 PDF／Whitepaper，不將整理者補寫的建議欄位直接當老師規定 |
| `20261207_上課錄音.txt` 及[錄音重點整理](./hw3-work/lab-notes/20261207_上課錄音_Whitepaper與HW3重點整理.md) | 沿用既有網站、在 local 掃描、修補後重掃、寫報告；Whitepaper 的 30 頁無須逐頁全做，至少練習一兩個工具 | 控制作業規模：聚焦能產生有效證據的工具與問題，不為湊工具數或漏洞數擴張範圍 |
| 使用者本次決定 | 專案已在本機、不 fork；Mac 原生安裝 Kali 相關工具；只准掃描 `localhost:3001`；作業目錄備份到指定 GitHub 倉庫 | 執行時的硬性邊界，優先於教材中較寬泛的示範方法 |

**需區分的兩個系統：**Whitepaper 示範 `AIIS-DIC2-0921`，使用 Flask、SQLite 與 CWA 預報資料；本次標的使用 Next.js、TypeScript、Neon PostgreSQL 與 CWA 觀測資料。教材的 Python `validator.py`、Flask 路由、SQLite schema 及測試通過聲明不可直接移植到本專案。

**「Kali-C」的不確定性：**作業截圖有此字樣；兩份 PDF 未定義它。逐字稿對名稱的轉寫出現「KC／KDC／KEC／KCI／KVC」等差異，無法據此確認單一正式套件。若取得老師補充資料，再核對工具；現階段以 Mac 原生可用、也列於 Kali 網站工具清單的工具進行具名、可重現的掃描，不在報告中宣稱使用了未確認的「Kali-C」。

### Lab 01–18 與本次作業的對照

總表提供完整的**教學流程索引**；錄音說明無須逐頁完成 30 頁。本次只選擇能支持 HW3 三步驟的活動，將教材中的產出依下表整併，避免為每張投影片建立一份沒有實測內容的文件。

| 教材單元 | 教材主要目的 | 本次採用與產出 |
|---|---|---|
| Lab 01–02、06 | 固定合成資料、資料流、工作區與 Agent 範圍 | 採用「來源／假設／邊界先行」；記入 `scope.md`、`architecture.md`。固定資料僅在需要驗證 R01 時建立，不複製教材的 Flask 資料表 |
| Lab 03–05 | TryHackMe 與 URL／HTTP Request／Response 入門 | 作為概念對照；用本機 3001 的真實路由在 `architecture.md` 記錄方法、標頭、狀態與資料流。TryHackMe 是選讀，不列為 HW3 掃描目標 |
| Lab 07–09 | 唯讀安全審查、CIA 需求、Agent 計畫審查 | 採用五類防禦需求與「需求 → 控制 → 驗收 → 證據」；記入 `security-plan.md` 與 `review.md` |
| Lab 10–12 | 六欄資料契約、T01–T07、純函式與測試判定 | 若 R01 查出可驗證缺口，先寫 `data-contract.md` 和固定案例，再以現有 TypeScript 測試驗證，結果進 `test-evidence.md`；教材 Python `validator.py` 只作設計參考 |
| Lab 13 | 公開錯誤與內部紀錄分流 | 在 `security-plan.md` 寫錯誤規格；若列為實際修補，另產 `error-contract.md` 與案例證據 |
| Lab 14 | CWA API 金鑰與秘密管理 | 唯讀審查公開設定文件及程式使用點，產 `secret-management-review.md`；不讀取 `.env` 或真實秘密 |
| Lab 15 | SAST 告警分類與修正驗收 | 對本專案 TypeScript 執行 Semgrep；產 `sast-review.md`，逐項區分已確認、待確認、誤報與已改善 |
| Lab 16 | Agent 建議、Diff 與越界風險 | 在 `diff-review.md` 記錄需求外修改、秘密暴露、缺證據結論與接受／修正／暫停理由；需要時另列 `agent-risk-review.md` |
| Lab 17–18 | 五階段閉環與證據追溯 | 以 `sdlc-report.md` 與 `evidence-index.md` 串起 SCAN、PROPOSE、FIX、RE-SCAN、VERIFY 及每筆原始證據 |
| 第 28–30 頁 | 交件規準、思考題、最終整合 | 完成 `submission-checklist.md` 與 `final-security-report.md`；十道題作自我檢查，報告以相關題目說明原理、專案例子、證據及限制 |

**總表與原始教材的差異處理：**第 6 頁早期版使用 FastAPI／`weather.json`，修正版與 Whitepaper 改用 Flask／SQLite；兩者都是教學示例，本作業皆以實際 Next.js 路由與資料流為準。總表在 Lab 10–11 列 T01–T06，Lab 12 列 T01–T07；Whitepaper 對完整固定矩陣列出 T01–T07。本作業若需要固定資料案例，先依本專案欄位制定矩陣，不直接照搬任一組示例。總表的「操作邊界／安全限制」欄部分明示為建議欄位；本次實際邊界以使用者指定的 `localhost:3001` 為準。

## 3. 標的、資料流與操作邊界

| 項目 | 已知現況／決定 | 實作前核對 |
|---|---|---|
| 網站程式碼 | `/Users/summer/NCHU_project/AIIS_L03/taiwan-weather-site` | 重新記錄 branch、commit、工作樹差異；目前已有與 HW3 無關的未提交文件 |
| 本機網站 | `http://localhost:3001`；`localhost:3000` 是 Open WebUI | 確認 3001 回應的確是天氣網站，記錄開發或部署模式 |
| 公開頁面與 API | 首頁 `/`、`GET /api/weather` | 核對當前路由及回應；HTTP 200 僅表示請求成功類別 |
| 受保護入口 | `/api/refresh` 以 `CRON_SECRET` 保護，可能觸發 CWA 同步與 Neon 寫入 | 只唯讀審查其程式與授權邊界；不帶有效秘密執行同步 |
| 外部依賴 | CWA API、Neon、地圖底圖、正式 Vercel 站 | 這些均不是掃描標的，不對它們發出探測或攻擊請求 |
| 作業文件 | `AIIS_HW3/hw3-work/` | 記錄每一項實際執行結果與限制 |

概念資料流：`GitHub Actions → /api/refresh → CWA → 驗證 → Neon → /api/weather → 本機網站畫面`。本次只掃描 Mac 本機 3001 對外呈現的公開介面及本機原始碼；資料流中的 CWA、Neon 與正式站只作架構審查，不作掃描標的。

### 不可逾越的掃描界線

1. **唯一允許的動態掃描目標：**`http://localhost:3001`，或同一台 Mac 的等價迴圈位址 `http://127.0.0.1:3001`。不得掃描其他本機埠、區域網路、公開 IP、Vercel 正式站或任何外部站台。
2. 掃描器的爬取範圍、目標清單與重新導向必須鎖定本機 3001；不得跟隨至 CWA、Neon、地圖、字型、CDN 等外部網域。若無法保證此設定，停止該工具的動態掃描。
3. 不進行高負載、破壞性或可能造成資料寫入的測試；不對 `/api/refresh` 送出有效授權請求。不將真實金鑰、資料庫字串、環境檔或未遮蔽日誌放入掃描工具、報告或 GitHub。
4. `npm audit` 若連到套件登錄服務查詢公告，應註明它是**相依套件公告查詢**，不是對外站進行網站掃描；如使用者要求完全離線，該步驟須另作安排並標記限制。

## 4. 執行環境與最小工具組合

本次在 **macOS 本機**安裝與執行工具，不建立 Kali 虛擬機或 Docker 掃描容器。工具準備先確認是否已存在、官方安裝來源、版本與輸出格式，再安裝缺少者；掃描工具不加入天氣網站的 `package.json`。

| 工具 | 角色 | 目前規劃 |
|---|---|---|
| OWASP ZAP | 網站／HTTP 被動分析，檢查公開回應及安全標頭 | 動態掃描主工具；先設定單一目標與外站排除，保存原始輸出 |
| Semgrep | Next.js／TypeScript 原始碼 SAST | 靜態分析主工具；保存規則集與原始告警，不自動接受工具結論 |
| `npm audit` | `package-lock.json` 的已知套件漏洞查詢 | 輔助檢查；不直接執行自動升級或 `audit fix --force` |
| Nikto | Web 伺服器設定與資訊暴露的交叉檢查 | 只有在可將探測嚴格限制於 3001、且不產生不必要風險時使用 |

老師口述「至少一兩個工具」，並未在可辨識的逐字稿中列出必裝的五個工具。本計畫以 ZAP 與 Semgrep 覆蓋動態及靜態兩層；其餘工具按驗證需求補充。Whitepaper 將 Bandit 作為 Python SAST 示例，本專案以 TypeScript 為主，Bandit 不列為主工具。

## 5. 需求與驗收矩陣（掃描前建立）

下表是**待檢查的需求與候選案例，不是已發現漏洞**。每項都要在正式初掃前補齊需求來源、控制規則、預期輸出及實際驗證方式。

| ID | 需求／課堂對應 | 預定檢查點 | 合格證據 |
|---|---|---|---|
| R01 | 天氣資料型態、範圍、來源與時效；Whitepaper 資料契約 | `lib/weather-validation.ts`、公開 API、既有測試 | 固定合成案例與實際程式行為；不將白皮書 T01–T07 直接當成此網站測試 |
| R02 | 權限與最小權限；錄音提及秘密／密碼保護 | `/api/refresh` 的授權判斷與路由設計 | 程式審查、可安全取得的未授權回應；無有效秘密及同步寫入 |
| R03 | 安全錯誤處理與資訊最小化；投影片 Lab 13 | 公開 API 回應、日誌處理 | 公開訊息與內部事件對照、適用的安全測試 |
| R04 | CWA API 金鑰與秘密管理；投影片 Lab 14 | 環境變數使用點、公開輸出、`.env.example`、`.gitignore` | 遮蔽後的審查紀錄；不讀取或曝光秘密值；不把 `.gitignore` 當成歷史安全證明 |
| R05 | 安全標頭；錄音中的修補前後例子 | 首頁與公開 API HTTP 標頭 | 同一模式下的修補前後回應、每項標頭的適用理由 |
| R06 | SAST 與套件公告；投影片 Lab 15 | TypeScript 原始碼、鎖定檔 | 規則／公告、受影響位置、上下文、判定及修補決策 |
| R07 | 功能正確與可用性；Whitepaper VERIFY | 首頁、`/api/weather`、既有測試 | 前後功能基準、測試原始輸出與失敗分析 |

錄音提到「新增登入／密碼保護」是可能的改善**例子**，不是公開天氣網站的必做功能。任何新增功能都要由已確認的需求支持，不能只為增加修補數量而加入。

## 6. 分階段執行、驗證與停止條件

### 1. 基準與工具準備 → 驗證：標的和版本可重現

- **做法：**記錄天氣網站 branch、commit、工作樹差異、Node／Next.js／掃描器版本、3001 的執行模式、首頁與公開 API 的基準狀態；確認工具的目標限制生效。
- **產出：**`lab-notes/scope.md`、`architecture.md`、`evidence/baseline/`；Lab 03–05 的 HTTP 概念直接對照本專案真實路由。
- **通過：**可明確指出掃描的是哪個版本、哪個模式、哪些路由；基準證據不含秘密。
- **停止：**3001 不是預期網站、工具無法排除外站或工作樹變更來源不明。

### 2. SCAN：初掃與告警判讀 → 驗證：結果有原始依據

- **做法：**先完成 R01–R07 的需求規格，再對本機 3001 的允許路由做低負載被動掃描，對原始碼做 Semgrep，對套件做公告查詢。保存工具設定、完整輸出與摘要；逐項人工比對實際程式及回應。
- **產出：**`lab-notes/security-plan.md`、`review.md`、`secret-management-review.md`、`sast-review.md`、`evidence/scan-before/`。若 R01 或 R03 成為實際修補項目，另建 `data-contract.md` 或 `error-contract.md`。
- **通過：**每項告警都有位置、工具規則、原始輸出與「已確認／待確認／誤報／不適用」判定；未必需要五項漏洞。
- **停止：**有外站請求、狀態變更、工具錯誤或缺乏足夠上下文。

### 3. PROPOSE：選定最小修補 → 驗證：每項變更有需求與測試

- **做法：**依風險、證據與功能影響排序；寫下每項問題的確認證據、擬改檔案、預期安全效果、可能副作用及前後驗證案例。先定義測試預期，再修改程式。
- **產出：**`lab-notes/security-plan.md` 的修補決策、適用的 `validation-matrix.md`、`review.md` 中的人工審查決議。
- **通過：**每項預定修補可追溯至需求 ID 和初掃結果，且變更範圍可控制。
- **停止：**需要真實秘密、正式資料寫入、無法隔離既有未提交變更，或需求不明。

### 4. FIX：在原網站精準修改 → 驗證：Diff 只含必要變更

- **做法：**在現有 `taiwan-weather-site` 專案修改已確認問題；保留修補前後差異。若是資料驗證問題，沿用本專案 TypeScript 模組及測試，不套用 Flask／Python 教學檔。
- **產出：**網站程式差異、`lab-notes/diff-review.md`、需求／檔案／案例對照；Lab 16 的 Agent 建議與越界風險一併記錄。
- **通過：**每一處修改都有目的及驗收方式；與原有無關變更能清楚區分。
- **停止：**擴及無關功能、出現功能退化或需要操作未授權的正式系統。

### 5. RE-SCAN：同條件重掃 → 驗證：前後可比較

- **做法：**使用相同執行模式、目標路由、工具版本與規則重掃；逐項比對告警減少、持續或新增的原因。
- **產出：**`evidence/scan-after/`、前後比較表、更新後 `sast-review.md`。
- **通過：**有原始資料支持告警變化，掃描不能確認的控制另外列明。
- **停止：**環境或規則不同而無法有效比較。

### 6. VERIFY：安全需求與功能回歸 → 驗證：修補有效且網站可用

- **做法：**跑與修補相關的固定測試、既有測試、lint、型別及建置檢查；核對首頁、公開 API、適用的錯誤與授權行為。合成資料僅供隔離測試，不寫入 Neon。
- **產出：**`lab-notes/test-evidence.md`、`sdlc-report.md`、`evidence-index.md`、`evidence/verification/`。
- **通過：**每個案例都有需求、預期、實際、原始輸出與 PASS／FAIL／ERROR／HOLD 判定；正常天氣功能未退化。
- **停止：**測試失敗或結果矛盾；回到問題判讀與修補，不將未通過項目寫成完成。

### 7. REPORT：完成修補報告 → 驗證：讀者可追溯與重現

- **做法：**按「標的與版本 → 架構與範圍 → 需求 → 工具／設定 → 初掃結果 → 告警判讀 → 修補 Diff → 重掃 → 功能測試 → 限制與反思」撰寫。對每項發現標示確認程度；清楚說明不曾測試的控制。
- **產出：**`submission/final-security-report.md`、`submission/submission-checklist.md`。
- **通過：**至少一項改善可從需求一路追到原始掃描、差異、重掃及驗收；課堂投影片 28 的六項評量面向皆有對應內容。
- **停止：**報告聲明與原始證據不一致，或含有秘密、個資及不必要的內部資訊。

### 8. BACKUP：備份至指定 GitHub 倉庫 → 驗證：遠端檔案可取得

- **做法：**核對遠端倉庫現況與可見性；整理根目錄 README、教材、規劃、錄音整理及 `hw3-work/` 的可分享成果。建立適當 `.gitignore`，逐檔檢查秘密與掃描原始輸出。`AIIS_HW3.pdf` 約 68 MiB，先決定 Git LFS 處理方式；建立可辨識的 commit，推送並核對遠端檔案清單。
- **產出：**[iloveu-tw/AIIS_HW3](https://github.com/iloveu-tw/AIIS_HW3) 的版本紀錄、遠端 commit 與備份檢查結果。
- **通過：**README、完整報告、必要證據及預定教材可由遠端取得；未上傳的項目和原因明列。
- **停止：**遠端既有內容會被覆蓋、檔案含秘密、LFS／容量限制未處理或遠端內容與本機不一致。

GitHub 一般 Git 對超過 50 MiB 的單檔提出警告，超過 100 MiB 會封鎖；大型 PDF 的備份方式須在推送前確定。[GitHub 官方大型檔案說明](https://docs.github.com/en/repositories/working-with-files/managing-large-files/about-large-files-on-github)

## 7. 目錄、檔案及證據規格

```text
AIIS_HW3/
├── README.md                                 # 作業首頁與進度
├── HW3_完整執行計畫.md                        # 本計畫，後續執行的主要依據
├── HW3_天氣網站安全掃描與修補_執行規劃.md       # 初版規劃，保留形成過程
├── AIIS_HW3.pdf / AIIS_Security_Whitepaper.pdf
├── iLearning_AIIS_HW3.png / 20261207_上課錄音.txt / 原有筆記
└── hw3-work/
    ├── lab-notes/                            # 錄音整理、需求、判讀、Diff、測試與索引
    ├── evidence/
    │   ├── baseline/                         # 版本與掃描前功能基準
    │   ├── scan-before/                      # 初掃原始輸出
    │   ├── scan-after/                       # 重掃原始輸出
    │   └── verification/                     # 測試與功能回歸輸出
    └── submission/                           # 最終報告與交付核對表
```

`lab-notes/` 的核心文件包括 `scope.md`、`architecture.md`、`security-plan.md`、`review.md`、`secret-management-review.md`、`sast-review.md`、`diff-review.md`、`test-evidence.md`、`sdlc-report.md` 及 `evidence-index.md`。`data-contract.md`、`validation-matrix.md`、`error-contract.md`、`agent-risk-review.md` 依實際確認的修補需求建立；未建立時，在最終報告說明該 Lab 產出如何整併或為何不適用。`submission/` 放 `final-security-report.md` 與 `submission-checklist.md`。

每筆證據至少記錄：需求 ID、案例或告警 ID、時間、網站版本、執行模式、工具及規則版本、目標／輸入、預期、實際、判定與理由、原始輸出路徑。掃描前後必須有相同條件或明確差異說明。記錄需可追溯、可重現、最小揭露。空目錄本身不會被 Git 追蹤，待產生實際檔案後再核對備份內容。

## 8. 投影片評分面向與交件核對

`AIIS_HW3.pdf` 投影片 28 與 Whitepaper 第 15 頁的百分比是 **Lab 建議評分規準**，正式 HW3 評分仍以授課公告為準。

| 面向 | 教材建議配分 | 報告對應證據 |
|---|---:|---|
| 架構與資料流 | 15 | 網站版本、元件、路由、資料流及信任邊界 |
| 安全需求 | 20 | R01–R07 的來源、控制規則與驗收條件 |
| Agent Prompt | 15 | 任務、背景、操作範圍、產出、驗收與停止條件 |
| 修正與 Diff | 20 | 每項修補的前後差異及需求追溯 |
| 測試證據 | 20 | 初掃、重掃、固定測試、功能回歸的原始結果 |
| 反思及限制 | 10 | 誤報、待確認、未測範圍及剩餘風險 |

## 9. 現階段事實、未決事項與啟動條件

**目前已完成：**已核對作業截圖、兩份 PDF、Gemini Notebook Lab 總表、上課錄音及既有網站架構；已建立 HW3 目錄、根目錄 README、錄音摘要及本計畫，並將規劃與教材首次備份至指定 GitHub 倉庫；曾確認開發模式 `localhost:3001` 的首頁及 `/api/weather` 回傳 HTTP 200。這些不構成任何資安掃描通過證據。

**尚未完成：**工具安裝、正式初掃、告警判讀、網站修補、重掃、功能驗收、最終報告，以及最終成果完成後的再次 GitHub 備份。

**待確認：**「Kali-C package」的正式來源；掃描時採用的本機執行模式；老師要求的課堂平台上傳格式。這些不影響已確定的硬性限制：在 macOS 本機作業，動態掃描只針對 `localhost:3001`。

進入正式實作前，先按第 6 節步驟 1 建立版本與目標基準。每完成一階段即檢查其通過條件；未通過時依停止條件處理並記錄原因，不跳到下一階段冒充完成。
