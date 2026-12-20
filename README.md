# 台北市 YouBike 2.0 排程收集工具

定時從台北市政府開放資料抓取 YouBike 2.0 即時站點狀態，並存入本機 SQLite 資料庫 `ubike.db` 的 `taipei` 資料表（預設每 3 分鐘執行一次，以 `(mday, updateTime, sno)` 為主鍵避免重複寫入）。

## 專案結構

```text
ubike_schedule/
├── get_ubike.py        # 排程抓取與寫入 SQLite 主程式
├── run_ubike.bat       # Windows 啟動批次檔
├── ubike.db            # 本機 SQLite 資料庫（已忽略，不納入版控）
├── requirements.txt    # 相依套件清單
└── .gitignore          # Git 忽略清單
```

## 環境需求與安裝

```powershell
pip install -r requirements.txt
```

## 使用方式

直接執行 Python 程式：

```powershell
python get_ubike.py
```

或雙擊執行 `run_ubike.bat`（預設路徑為 `C:\app\ubike_schedule`）。首次執行時會自動建立 `ubike.db`。

按 `Ctrl+C` 可停止排程並顯示總運行時間。

## 資料表結構（`taipei`）

- 資料來源：`https://tcgbusfs.blob.core.windows.net/dotapp/youbike/v2/youbike_immediate.json`
- 主要欄位：`mday`、`updateTime`、`sarea`、`sno`、`sna`、`ar`、`latitude`、`longitude`、`act`、`Quantity`、`available_rent_bikes`、`available_return_bikes`
- 主鍵：`(mday, updateTime, sno)`（使用 `INSERT OR IGNORE` 寫入）
- 篩選條件：僅保留 `act == "1"`（營運中）並去除空值與重複資料
