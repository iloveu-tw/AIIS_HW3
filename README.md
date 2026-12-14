# AIIS HW3｜天氣網站安全掃描與修補

## 作業標的

- 網站原始碼：本機既有的 `taiwan-weather-site` 專案。
- 唯一允許的動態掃描目標：`http://localhost:3001`（或本機等價位址 `http://127.0.0.1:3001`）。
- `localhost:3000` 是其他服務；正式站、CWA、Neon、地圖供應商及任何外部站台都不屬於掃描範圍。
- GitHub 備份倉庫：[iloveu-tw/AIIS_HW3](https://github.com/iloveu-tw/AIIS_HW3)。

## 作業進度

目前完成作業要求、課堂 PDF 與既有網站架構的規劃，規劃與教材已備份至本 GitHub 倉庫；尚未安裝掃描工具、執行弱點掃描、修補或產出最終交件報告。各階段的實際結果以 `hw3-work/` 中的證據與最終報告為準，不以規劃內容代替實測結論。

## 目錄

```text
AIIS_HW3/
├── README.md
├── HW3_完整執行計畫.md
├── HW3_天氣網站安全掃描與修補_執行規劃.md
├── aiis-hw3-labs-table.md
├── AIIS_HW3.pdf
├── AIIS_Security_Whitepaper.pdf
├── iLearning_AIIS_HW3.png
├── 20261207_課程筆記.txt
├── 20261207_上課錄音.txt
├── AIIS-HW3_notes.txt
├── Hands-On-Artificial-Intelligence-for-Cybersecurity-master/
├── Hands-On-Artificial-Intelligence-for-Cybersecurity-master-20261207T114401Z-1-001.zip
└── hw3-work/
    ├── lab-notes/       # 架構、需求、告警判讀、差異與驗收紀錄
    ├── evidence/        # 基準、初掃、重掃與測試原始證據
    └── submission/      # 最終報告與交件核對
```

完整的步驟、Lab 01–18 對照、驗收標準、工具候選、停止條件與 GitHub 備份流程見 [HW3 完整執行計畫](./HW3_完整執行計畫.md)。計畫已與 [Gemini Notebook 整理的 Lab 總表](./aiis-hw3-labs-table.md)交叉核對；[初版執行規劃](./HW3_天氣網站安全掃描與修補_執行規劃.md)保留規劃形成過程。工作產出依 `SCAN → PROPOSE → FIX → RE-SCAN → VERIFY` 建立證據鏈。

課堂口述中與 Whitepaper、HW3 有關的內容，見 [2026-12-07 上課錄音重點整理](./hw3-work/lab-notes/20261207_上課錄音_Whitepaper與HW3重點整理.md)。

## GitHub 備份原則

本倉庫保存 HW3 教材、規劃、經檢查的掃描證據與交件成果；網站原始碼仍由原有的天氣網站倉庫管理，不複製進此倉庫。上傳前須檢查檔案清單並遮蔽秘密與不必要的敏感資訊；含個人行程的課堂清單不納入公開備份。每次上傳後核對遠端 commit 與檔案清單；尚未上傳的內容不得標成「已備份」。
