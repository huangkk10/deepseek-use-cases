# DeepSeek 研究專案 - 檔案整理完成

此專案已完成檔案重新整理，將所有相關檔案按功能分類到對應的資料夾中。

## 📁 專案結構總覽

```
deepseek_research/
├── database/                 # 資料庫建立和管理
│   ├── create_database_fixed.py
│   ├── create_database_deepseek.py
│   └── README.md
├── api/                      # API 服務檔案
│   ├── database_api_fixed.py
│   ├── database_api_chinese.py
│   ├── database_api_deepseek.py
│   └── README.md
├── knowledge_base/           # 知識庫轉換工具
│   ├── create_knowledge.py
│   ├── database_to_knowledge.py
│   └── README.md
├── tests/                    # 測試檔案
│   ├── test_chinese_response.py
│   ├── test_external_db.py
│   └── README.md
├── docs/                     # 專案文檔
│   ├── knowledge_base_solution.md
│   ├── vector_database_update.md
│   └── README.md
├── company.db               # SQLite 資料庫檔案
└── README.md               # 主要說明檔案
```

## 🎯 資料夾功能說明

### `database/` - 資料庫管理
包含所有資料庫建立和管理的 Python 腳本：
- 員工資料管理
- 專案資料管理  
- SQLite 資料庫操作
- UTF-8 編碼支援

### `api/` - API 服務
提供 RESTful API 服務，整合 DeepSeek AI：
- Flask 網頁服務框架
- DeepSeek AI 整合
- 自然語言查詢支援
- 跨域請求支援 (CORS)

### `knowledge_base/` - 知識庫工具
資料庫轉知識庫的轉換工具：
- 多格式匯出 (TXT/JSON/MD)
- Q&A 資料集生成
- 向量資料庫準備
- DeepSeek 知識庫整合

### `tests/` - 測試模組
完整的測試框架：
- 中文回應測試
- 外部資料庫整合測試
- API 端點驗證
- 效能基準測試

### `docs/` - 專案文檔
技術文檔和說明：
- 知識庫解決方案文檔
- 向量資料庫更新指南
- API 使用說明
- 部署配置指南

## 🚀 快速開始

### 1. 建立資料庫
```bash
cd database
python create_database_fixed.py
```

### 2. 啟動 API 服務
```bash
cd api
python database_api_fixed.py
```

### 3. 轉換知識庫
```bash
cd knowledge_base
python database_to_knowledge.py
```

### 4. 執行測試
```bash
cd tests
python test_external_db.py
```

## 🛠️ 技術特色

### DeepSeek AI 整合
- ✅ 本地 Ollama 支援
- ✅ DeepSeek-R1 14B 模型
- ✅ 自然語言查詢
- ✅ 中文完美支援

### 資料庫功能
- ✅ SQLite 輕量級資料庫
- ✅ 完整的 CRUD 操作
- ✅ 複雜查詢支援
- ✅ 統計分析功能

### API 服務
- ✅ RESTful API 設計
- ✅ JSON 資料格式
- ✅ 跨域請求支援
- ✅ 錯誤處理機制

### 知識庫轉換
- ✅ 多格式匯出支援
- ✅ 向量資料庫準備
- ✅ RAG 應用整合
- ✅ 語意搜尋優化

## 📋 安裝需求

```bash
# 基本套件
pip install flask flask-cors requests sqlite3

# 測試套件
pip install pytest

# AI 整合 (本地已安裝)
# Ollama + DeepSeek-R1:14b
```

## 🔗 網路配置

- **DeepSeek 主機**: `10.10.172.5:11434`
- **API 服務**: `localhost:8888`
- **外部資料庫**: `10.252.170.171:8888`

## 📚 使用說明

每個資料夾都包含詳細的 `README.md` 檔案，提供：
- 檔案功能說明
- 使用方式介紹
- 程式碼範例
- 故障排除指南

## ⚡ 重要提醒

- 所有檔案已按功能分類整理
- 保持原始檔案內容不變
- 新增詳細的說明文檔
- 支援中文繁體介面
- 整合 DeepSeek AI 功能

現在專案結構清晰，檔案組織有序，便於開發和維護！
