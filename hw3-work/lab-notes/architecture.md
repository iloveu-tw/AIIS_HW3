# 天氣網站實際架構與信任邊界

本作業標的是現有 **Next.js／React／TypeScript** 網站。Whitepaper 的 Flask、SQLite、FastAPI 是教學例子，不是此網站的實作。

```mermaid
flowchart LR
  U[本機瀏覽器] -->|GET /| N[Next.js localhost:3001]
  U -->|GET /api/weather| N
  N -->|唯讀查詢| D[(Neon PostgreSQL)]
  G[GitHub Actions 排程] -->|Bearer 授權 /api/refresh| N
  N -->|取氣象資料| C[CWA API]
  N -->|驗證後同步| D
  U -->|地圖圖磚| M[Esri / OSM]
```

| 邊界 | 實際程式 | HW3 檢查方式 |
|---|---|---|
| 公開頁面與瀏覽器 | `app/page.tsx`、`app/layout.tsx`、`components/WeatherMap.tsx` | 本機首頁回應與畫面；不讓掃描器連到外部圖磚 |
| 公開氣象 API | `app/api/weather/route.ts` | 本機單次 GET、標頭與回應型態；不掃描 Neon |
| 同步授權 | `app/api/refresh/route.ts` | 靜態審查 Bearer 比對及錯誤路徑；不帶有效密鑰、不觸發寫入 |
| 上游驗證與資料儲存 | `lib/weather-sync.ts`、`lib/weather-validation.ts`、`lib/database.ts` | 靜態審查及本機合成資料測試；不探測 CWA／Neon |

目前 `GET /api/weather` 會經由網站正常查詢 Neon；這是應用程式的既有唯讀資料流，並非對 Neon 的掃描。地圖載入可能由使用者瀏覽器向 Esri／OSM 取得圖磚；這些網域不列入工具掃描範圍。
