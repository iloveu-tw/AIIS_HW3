# 秘密管理與最小揭露審查

審查範圍是 `app/api/refresh/route.ts`、`lib/weather-sync.ts`、`lib/database.ts`、`.env.example`、網站 `.gitignore`，以及 HW3 將上傳的證據檔。**沒有讀取 `.env` 或 `.env.local` 的值，也未送出有效授權的 `/api/refresh` 請求。**

| 控制 | 觀察 | 界限 |
|---|---|---|
| 同步授權 | `CRON_SECRET` 從環境變數讀取；`/api/refresh` 先檢查設定，再以 Bearer 值長度與 `timingSafeEqual` 比對 | 以靜態審查為主，未用真實憑證做端對端寫入測試 |
| CWA 金鑰 | `CWA_API_KEY` 從環境變數讀取並用於上游請求 | 未向 CWA 發出掃描或測試請求；未驗證上游帳戶權限 |
| 資料庫連線 | `DATABASE_URL` 從環境變數讀取；公開 `/api/weather` 正常查詢既有資料 | 未讀取連線字串，未探測 Neon；網站正常唯讀查詢不等於對 Neon 掃描 |
| 公開錯誤 | `/api/weather` 捕捉資料庫錯誤後回固定代碼與中文訊息；`/api/refresh` 未授權回固定訊息 | 未誘發真實資料庫故障或同步錯誤，故未驗證所有錯誤分支 |
| 檔案備份 | 網站 `.gitignore` 忽略常見環境檔；HW3 的 `evidence/raw-local/` 不進 Git；對本次 HW3 證據執行字串檢查，未找到常見金鑰賦值／連線字串模式 | `.gitignore` 不能證明 Git 歷史無秘密；未做完整歷史秘密掃描 |

公開報告只呈現變數名稱、控制方式及遮蔽後證據，不列出實際密鑰或憑證。
