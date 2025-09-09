# 測試模組

此目錄包含所有的測試檔案，用於驗證 DeepSeek 與資料庫整合的功能。

## 檔案說明

### `test_chinese_response.py`

專門測試中文回應功能的測試檔案：

- **中文自然語言處理測試**
- **DeepSeek 中文回應驗證**  
- **Mock 資料庫查詢測試**
- **繁體中文編碼測試**

主要測試功能：
- 員工資料中文查詢
- 專案資料中文分析
- 薪資統計中文報告
- 部門資訊中文展示

### `test_external_db.py`

外部資料庫整合的綜合測試檔案：

- **資料庫 API 連接測試**
- **DeepSeek AI 整合測試**
- **自然語言查詢測試**
- **端對端功能驗證**

測試配置：
- DeepSeek 主機: `10.10.172.5:11434`
- 資料庫 API 主機: `10.252.170.171:8888`

## 執行測試

### 運行所有測試

```bash
cd tests
python -m pytest
```

### 運行特定測試

```bash
# 測試中文回應功能
python test_chinese_response.py

# 測試外部資料庫整合
python test_external_db.py

# 使用 pytest 運行特定測試
pytest test_chinese_response.py -v
pytest test_external_db.py -v
```

### 測試覆蓋率

```bash
pytest --cov=. --cov-report=html
```

## 測試需求

### 基本套件

```bash
pip install pytest requests sqlite3
```

### 測試環境

確保以下服務正在運行：

1. **DeepSeek Ollama 服務** (`10.10.172.5:11434`)
2. **資料庫 API 服務** (可選，用於外部測試)
3. **SQLite 資料庫檔案** (`company.db`)

## 測試場景

### 🌐 多語言測試

- 繁體中文查詢處理
- 英文混合查詢
- 特殊字符處理
- 編碼轉換驗證

### 🤖 AI 整合測試

- DeepSeek 模型回應測試
- 自然語言理解驗證
- 查詢準確性評估
- 回應時間測量

### 📊 資料庫測試

- CRUD 操作驗證
- 複雜查詢測試
- 統計功能驗證
- 錯誤處理測試

### 🔗 整合測試

- API 端點連通性
- 跨服務通信
- 錯誤恢復機制
- 效能基準測試

## 測試結果

測試結果會自動生成報告，包含：

- **測試通過率統計**
- **效能基準數據**
- **錯誤日誌記錄**
- **覆蓋率分析報告**

## 故障排除

### 常見問題

1. **連接超時**：檢查網路配置和服務狀態
2. **編碼錯誤**：確認 UTF-8 編碼設定
3. **模型未載入**：等待 DeepSeek 模型載入完成
4. **API 錯誤**：驗證端點 URL 和參數格式

### 調試技巧

```bash
# 啟用詳細日誌
python test_external_db.py --debug

# 測試特定功能
pytest -k "test_chinese" -v

# 生成詳細報告
pytest --tb=long --capture=no
```
