# API 服務模組

此目錄包含所有與 DeepSeek 資料庫整合相關的 API 服務檔案。

## 檔案說明

### `database_api_fixed.py`
主要的資料庫 API 服務，提供完整的 RESTful 端點：
- **健康檢查**: `GET /health`
- **員工資料**: `GET /api/employees`
- **部門查詢**: `GET /api/employees/department/<dept>`
- **專案資料**: `GET /api/projects`
- **自然語言查詢**: `POST /api/query`
- **統計資料**: `GET /api/stats`

### `database_api_chinese.py`
中文優化版本的 API 服務，增強中文支援：
- 包含繁體中文介面優化
- 增強的 DeepSeek AI 整合
- 專門的中文自然語言處理

### `database_api_deepseek.py`
專注於 DeepSeek AI 整合的 API 版本：
- **DeepSeek 查詢**: `POST /api/deepseek/query`
- 完整的 AI 驅動資料庫查詢
- 本地 Ollama 整合

## 安裝需求

```bash
pip install flask flask-cors requests sqlite3
```

## 使用方式

### 啟動 API 服務
```bash
# 使用標準版本
python database_api_fixed.py

# 使用中文優化版本
python database_api_chinese.py

# 使用 DeepSeek 專用版本
python database_api_deepseek.py
```

### API 測試
```bash
# 健康檢查
curl http://localhost:8888/health

# 獲取所有員工
curl http://localhost:8888/api/employees

# 自然語言查詢
curl -X POST http://localhost:8888/api/query \
  -H "Content-Type: application/json" \
  -d '{"question": "技術部有哪些員工？"}'

# DeepSeek AI 查詢
curl -X POST http://localhost:8888/api/deepseek/query \
  -H "Content-Type: application/json" \
  -d '{"question": "分析公司的薪資結構"}'
```

## 網路配置

- **本地存取**: `http://localhost:8888`
- **外部存取**: `http://10.10.172.5:8888`
- **DeepSeek 整合**: `http://10.10.172.5:11434`

## 特色功能

### 🤖 AI 驅動查詢
- 直接整合 DeepSeek-R1 14B 模型
- 支援複雜的自然語言查詢
- 智能資料分析和建議

### 🌐 多語言支援
- 完整的繁體中文支援
- 中英文混合查詢
- 本地化錯誤訊息

### 📊 豐富的端點
- RESTful API 設計
- 完整的 CRUD 操作
- 統計和分析功能

### 🔒 企業級功能
- CORS 跨域支援
- 錯誤處理和日誌
- 可擴展的架構設計
