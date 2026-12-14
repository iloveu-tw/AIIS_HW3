# AIIS HW3 執行步驟細節

> 作業：HW3: web 加上 安全掃描和修補（人工智慧與資訊安全，個人作業，10%）
> 期限：2026-12-26（星期六），允許遲交
> 掃描目標：本機 localhost 的網站，不掃任何外部網站
> 整理日期：2026-12-14

## 整體流程總覽

| 階段 | 對應作業步驟 | 用到的工具 | 產出 |
|---|---|---|---|
| 0 環境準備 | 前置 | Git、Python、Docker 或 UTM、Homebrew | 可運作的掃描環境 |
| 1 建站 | Step 1 | GitHub fork、git clone、Flask | localhost 網站可開啟 |
| 2 理解與需求 | Step 2 前置 | AI Agent（Antigravity／ChatGPT／Claude） | architecture.md、security-plan.md |
| 3 掃描 | Step 2 | Nmap、Nikto、OWASP ZAP、Bandit | 掃描原始輸出、弱點清單 |
| 4 修補 | Step 3 | AI Agent、Git Diff、pytest | 修補後程式碼、diff-review.md |
| 5 重掃驗證 | Step 3 | 同階段 3 工具、pytest | 前後對照、test-evidence.md |
| 6 報告繳交 | Step 3 | Markdown → PDF、iLearning | 修補報告 |

---

## 階段 0：環境準備

### 環境需求
- macOS（Apple Silicon M2 Air）：Git、Python 3.11+、瀏覽器
- 掃描工具三選一（建議 A 或 C，免虛擬機）：
  - **A. Homebrew 直接安裝**（最輕便）：nmap、nikto
  - **B. Docker**：`kalilinux/kali-rolling` 容器，工具齊全但無 GUI
  - **C. UTM 虛擬機**：Kali ARM64 官方映像，完整 Kali 桌面（老師提到的 VirtualBox 路線，Mac 上用 UTM 代替）
- AI Agent：Antigravity（白皮書指定）或 ChatGPT／Claude，擇一即可，全程記錄 Prompt

### 指令（方案 A：Homebrew）
```bash
brew install nmap nikto
pip install bandit semgrep   # 原始碼靜態分析（SAST）
nmap --version && nikto -Version && bandit --version
```

### 指令（方案 B：Docker Kali）
```bash
docker pull kalilinux/kali-rolling
docker run -it --network host kalilinux/kali-rolling bash
# 容器內安裝工具
apt update && apt install -y nmap nikto whatweb
```
> 注意：macOS 的 Docker `--network host` 行為與 Linux 不同，容器內掃 localhost 可能掃到容器自己；若掃不到，改掃 `host.docker.internal`，或直接用方案 A。

### 指令（方案 C：UTM 虛擬機）
1. 到 kali.org 下載 **Apple Silicon (ARM64)** 版 Kali 映像（不要下 Intel 版）。
2. UTM 新增虛擬機，匯入映像，分配至少 4GB 記憶體、40GB 硬碟。
3. 網路用 Shared/NAT，虛擬機內掃描目標改用 Mac 的區網 IP 或 `10.0.2.2`（依 UTM 設定），網站需綁 `0.0.0.0` 才連得到。

---

## 階段 1：Step 1 — Fork 並在本機建站

### 指令
```bash
# 1. 先在 GitHub 網頁上 Fork 課程專案（或自己的 HW1 repo）
#    課程專案：https://github.com/huanchen1107/AIIS-DIC2-0921
# 2. Clone 自己的 fork
git clone https://github.com/<你的帳號>/AIIS-DIC2-0921.git
cd AIIS-DIC2-0921
git log -1 --format="%H %ci"   # 記錄版本，寫進報告

# 3. 建立虛擬環境並安裝相依套件
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt   # 若無此檔，依 README 安裝 flask 等

# 4. 設定環境變數（只用佔位或自己的金鑰，不可把真實金鑰寫進報告）
cp .env.example .env   # 編輯 .env 填入自己的 CWA_API_KEY，或用合成資料模式

# 5. 啟動網站
python app/main.py     # 實際指令依 README；Flask 預設 http://127.0.0.1:5000
```

### 驗證
```bash
curl -I http://127.0.0.1:5000/        # 應回 HTTP 200
curl -s http://127.0.0.1:5000/ | head # 確認回傳 HTML
```
- 瀏覽器開 `http://localhost:5000` 截圖存證。
- 建立產出目錄：`mkdir -p lab-notes scan-results`，所有作業產出放這裡，不動正式資料庫。

---

## 階段 2：理解系統與安全需求（AI Agent 輔助）

### 提示詞 1：架構整理（白皮書 Prompt 04 改寫）
```
你是安全開發課程助教。唯讀整理這個專案的 README.md 與 plan.md，
建立元件、檔案、輸入、輸出、責任與資料來源的對照表，
以 Mermaid 繪製資料流（CWA JSON → ETL → SQLite → Flask → 前端）。
標示文件已支持的事實與仍須確認的介面行為，輸出 lab-notes/architecture.md。
不修改任何原始程式，不讀取 .env 或真實金鑰，不執行外部操作。
```

### 提示詞 2：安全需求（白皮書 Prompt 15 改寫）
```
以 CIA、最小權限、秘密保護、可稽核性，依 architecture.md 整理六項安全需求。
每項包含需求編號、目的、控制規則、驗收條件、文件證據、待確認事項。
輸出 lab-notes/security-plan.md，等待我人工確認，不要自行批准。
```

### 提示詞 3：操作範圍（白皮書 Prompt 07 改寫）
```
先列出允許讀取的文件、獨立教學目錄、預期輸出與停止條件，輸出 lab-notes/scope.md。
僅處理本機 localhost 與合成資料，不讀取真實秘密、不更動正式資料庫、不操作其他系統。
先規劃，等待我審查。
```

---

## 階段 3：Step 2 — 掃描 localhost 弱點

> 前提：階段 1 的網站保持啟動中。所有掃描只針對 127.0.0.1。

### 工具 1：Nmap（連接埠與服務版本）
```bash
nmap -sV -sC 127.0.0.1 -oN scan-results/nmap-before.txt
nmap --script vuln -p 5000 127.0.0.1 -oN scan-results/nmap-vuln-before.txt
```
看點：開放了哪些 port、Flask/Werkzeug 版本是否暴露、是否有不必要的服務。

### 工具 2：Nikto（Web 弱點掃描）
```bash
nikto -h http://127.0.0.1:5000 -output scan-results/nikto-before.txt
```
看點：缺少的安全標頭（X-Frame-Options、X-Content-Type-Options 等）、伺服器版本揭露、危險檔案或目錄。

### 工具 3：OWASP ZAP（Web 弱點掃描，GUI 或 Docker）
```bash
# Docker 版（掃 host 上的網站）
docker run --rm -v $(pwd)/scan-results:/zap/wrk/:rw \
  ghcr.io/zaproxy/zaproxy:stable zap-baseline.py \
  -t http://host.docker.internal:5000 -r zap-before.html
```
看點：XSS、CSRF、安全標頭、Cookie 屬性等告警與風險等級。

### 工具 4：Bandit（Python 原始碼 SAST）
```bash
bandit -r app/ -f txt -o scan-results/bandit-before.txt
# 或 Semgrep
semgrep --config auto app/ --output scan-results/semgrep-before.txt
```
看點：`debug=True`、寫死的密碼/金鑰、不安全的函式呼叫、SQL 字串拼接等。

### 提示詞 4：弱點判讀（白皮書 Prompt 24 改寫）
```
閱讀 scan-results/ 內的掃描原始輸出與 security-plan.md。
依告警規則、檔案/位置、風險類別、證據、判斷、修補建議整理成審查表，
區分已確認、待確認、誤報並附理由，輸出 lab-notes/sast-review.md。
不要捏造掃描結果，不要提供攻擊方式或外部測試步驟。
```

### 本階段產出
- `scan-results/*-before.*`：各工具原始輸出（證據，不可事後改寫）
- `lab-notes/sast-review.md`：弱點清單與判讀

---

## 階段 4：Step 3 前半 — 修補

### 提示詞 5：修補方案（先提案、人工確認後才改）
```
依 sast-review.md 的弱點清單，提出最小修補方案：
每項列出對應弱點、要改的檔案與行號、修改方式、預期效果、可能的副作用。
先只提案，不要修改程式，等我確認。
```

### 常見修補對照（依實際掃描結果選用）
| 弱點類型 | 修補方式 |
|---|---|
| Flask debug 模式開啟 | `app.run(debug=False)`，正式環境關閉 debugger |
| 缺少安全標頭 | 用 `after_request` 加上 X-Content-Type-Options、X-Frame-Options、Content-Security-Policy |
| 伺服器版本揭露 | 移除或覆寫 Server 標頭 |
| 金鑰寫死在程式碼 | 改讀環境變數 `.env`，確認 `.gitignore` 有忽略 `.env` |
| 輸入未驗證 | 加入資料驗證（必填、型態、範圍），例如白皮書的 `validate_weather()` 模組 |
| 錯誤訊息洩漏內部資訊 | 公開回應只給簡短訊息與事件編號，細節寫內部紀錄 |
| SQL 字串拼接 | 改用參數化查詢 |

### 指令：記錄修補 Diff
```bash
git diff > lab-notes/fix.diff
git diff --stat
```

### 提示詞 6：Diff 審查（白皮書 Prompt 20 改寫）
```
整理 lab-notes/fix.diff，逐項對照 security-plan.md 的需求編號與 sast-review.md 的弱點。
列出變更目的、行為差異、未覆蓋需求、可能副作用及證據。
不進行額外修改，不自動批准，輸出 lab-notes/diff-review.md，等待我人工審查。
```

---

## 階段 5：Step 3 後半 — 重掃驗證（RE-SCAN + VERIFY）

### 指令：用同一批工具重掃
```bash
# 重啟修補後的網站後執行
nmap -sV -sC 127.0.0.1 -oN scan-results/nmap-after.txt
nikto -h http://127.0.0.1:5000 -output scan-results/nikto-after.txt
bandit -r app/ -f txt -o scan-results/bandit-after.txt
diff scan-results/nikto-before.txt scan-results/nikto-after.txt
```

### 指令：功能測試（確認修補沒弄壞網站）
```bash
curl -I http://127.0.0.1:5000/   # 仍應回 200
pytest -q                        # 若有單元測試；白皮書範例為 T01–T07 資料驗證測試
```

### 提示詞 7：驗證彙整（白皮書 Prompt 26 改寫）
```
彙整 SCAN、PROPOSE、FIX、RE-SCAN、VERIFY 五階段紀錄，
對每項弱點建立來源、修補方案、已核准變更、前後掃描證據與驗收判定（PASS/FAIL/HOLD）的追溯鏈。
未實際執行的項目標記待執行，不可寫成通過。輸出 lab-notes/sdlc-report.md。
```

---

## 階段 6：修補報告與繳交

### 報告結構（對應評分規準）
1. 架構與資料流（15%）：architecture.md 摘要＋資料流圖＋localhost 啟動證據
2. 安全需求（20%）：security-plan.md 六項需求
3. Agent Prompt（15%）：附上全程使用的提示詞原文
4. 掃描與修補（20%）：工具與指令、弱點清單、修補 Diff
5. 測試證據（20%）：重掃前後對照、功能測試結果、原始輸出檔名
6. 反思與限制（10%）：未修補項目、誤報判讀、掃描範圍限制（僅 localhost）

### 提示詞 8：報告彙整（白皮書 Prompt 30 改寫）
```
彙整 lab-notes/ 與 scan-results/ 的全部文件，依上述六個章節寫修補報告
lab-notes/final-security-report.md。分列已確認、待驗證、剩餘風險與下一步。
不得將未執行測試標記通過，不得捏造掃描數字；所有數字須能對應原始輸出檔案。
```

### 繳交前檢查
- [ ] 報告內無真實 API 金鑰、密碼等秘密
- [ ] 每個弱點都有修補前/後證據對照
- [ ] Prompt 紀錄完整附上
- [ ] 未完成項目誠實標示，不宣稱「已安全」
- [ ] 2026-12-26 前上傳 iLearning（格式依公告，建議 PDF＋原始碼連結）

---

## 安全邊界（全程適用）

- 只掃自己的 localhost 網站與 fork 原始碼；不掃外部網站、不探測他人系統。
- 不讀取或公開真實金鑰；報告只寫「秘密已遮蔽」與核對方式。
- 掃描告警不等於已證實漏洞，需人工判讀；HTTP 200 不等於安全。
- AI 產出必須人工審查 Diff 與證據，不能只看 AI 說「已完成」。
- 原始掃描輸出保存不改寫，作為可重現證據。
