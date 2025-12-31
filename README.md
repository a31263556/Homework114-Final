# 期末考專案：名言佳句管理系統

本專案為 Python 課程期末整合專案，結合  **爬蟲、資料庫、後端 API 與桌面 GUI** ，
實作一套完整的「名言佳句管理系統（CRUD）」。

---

## 一、使用技術

* Python 3
* Selenium（動態網頁爬蟲）
* SQLite3（資料庫）
* FastAPI（RESTful API）
* Tkinter（GUI 桌面應用程式）
* threading（避免 GUI 操作阻塞）

---

## 二、專案目錄結構

```
final-exam-project/
├── pacho.py         # Selenium 爬蟲程式
├── api.py           # FastAPI 後端 API
├── gui.py           # Tkinter 前端介面
├── quotes.db        # SQLite 資料庫（由 pacho.py 產生）
├── requirements.txt # 套件依賴清單
├── README.md        # 專案說明文件
├── swagger.png      # API Swagger 成果截圖
├── gui.png          # GUI 操作成果截圖
├── .gitignore       # 忽略 .db 與 __pycache__
└── LICENSE
```

---

## 三、執行步驟

### Step 1️⃣ 安裝套件

```bash
pip install -r requirements.txt
```

---

### Step 2️⃣ 執行爬蟲（建立資料庫）

```bash
python pacho.py
```

說明：

* 使用 Selenium 抓取動態網站：[http://quotes.toscrape.com/js/](http://quotes.toscrape.com/js/)
* 擷取多頁名言資料（作者、內容、標籤）
* 自動建立並寫入 `quotes.db` SQLite 資料庫

---

### Step 3️⃣ 啟動 FastAPI 後端 API

```bash
uvicorn api:app --reload
```

* API 服務位址：[http://127.0.0.1:8000](http://127.0.0.1:8000/)
* Swagger UI 文件：[http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)

#### 📌 API Swagger 成果畫面

![FastAPI Swagger UI](https://chatgpt.com/c/swagger.png)

---

### Step 4️⃣ 啟動 GUI 前端介面

```bash
python gui.py
```

* GUI 透過 HTTP 與 FastAPI API 進行資料存取
* 可即時顯示、編輯與管理名言資料

#### 📌 GUI 運作成果畫面

![名言佳句管理系統 GUI](https://chatgpt.com/c/gui.png)

---

## 四、系統功能說明

### 1️⃣ 後端 API 功能（FastAPI）

| 方法   | 路徑         | 說明          |
| ------ | ------------ | ------------- |
| GET    | /            | API Root 測試 |
| GET    | /quotes      | 取得全部名言  |
| POST   | /quotes      | 新增名言      |
| PUT    | /quotes/{id} | 更新指定名言  |
| DELETE | /quotes/{id} | 刪除指定名言  |

---

### 2️⃣ GUI 功能（Tkinter）

* Treeview 顯示名言清單（ID / 作者 / 名言內容 / 標籤）
* 點選資料後可於下方欄位進行編輯
* 功能按鈕說明：
  * **Refresh** ：重新載入資料
  * **Add** ：新增名言
  * **Update** ：更新名言
  * **Delete** ：刪除名言

---

## 五、程式碼規範與設計說明

### ✔ PEP8 程式碼規範

* 使用 snake_case 命名變數與函式
* 每個函式負責單一功能
* 適當空行與縮排，提升可讀性
* 行長控制在合理範圍內

---

### ✔ 註解說明

* 各主要函式皆有用途說明註解
* API 路由、資料庫操作、GUI 事件處理皆有清楚標示

---

### ✔ 例外處理（Exception Handling）

* SQLite 資料庫操作使用 `try / except` 避免程式中斷
* API 回傳適當錯誤訊息（HTTPException）
* GUI 操作錯誤時顯示提示訊息，避免程式崩潰

---

## 六、專案總結

本專案完整整合：

* Selenium 動態爬蟲
* SQLite 資料庫
* FastAPI RESTful API
* Tkinter 桌面 GUI

成功實作一套可新增、查詢、修改、刪除（CRUD）的名言佳句管理系統，
符合期末考專案所有要求。
