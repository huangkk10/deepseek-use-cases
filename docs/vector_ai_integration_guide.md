# 🤖 向量資料庫餵給 AI 完整指南

## 📋 概述

本文檔詳細說明如何將向量資料庫中的資料有效地餵給 AI（特別是 DeepSeek），實現智能查詢和分析。

## 🎯 核心概念

### 什麼是「餵給 AI」？
- **資料準備**：將結構化資料轉換為 AI 可理解的格式
- **上下文注入**：在查詢時將相關資料加入 AI 的提示詞中
- **語意檢索**：使用向量相似性找到最相關的資料
- **結果整合**：AI 結合檢索到的資料生成答案

## 🔄 完整流程

### 階段1：資料向量化
```python
import requests

def vectorize_data(text_content):
    """將文字資料轉換為向量"""
    response = requests.post(
        'http://10.10.172.5:11434/api/embeddings',
        json={
            'model': 'nomic-embed-text',
            'prompt': text_content
        }
    )
    return response.json()['embedding']

# 範例：向量化員工資料
employee_text = "張小明，技術部，軟體工程師，薪資75000元，2023年4月到職"
employee_vector = vectorize_data(employee_text)
print(f"向量維度: {len(employee_vector)}")  # 384維
```

### 階段2：向量資料庫存儲
```python
import weaviate

# 連接 Weaviate
client = weaviate.Client("http://10.10.172.5:8080")

# 建立 Schema
def create_employee_schema():
    schema = {
        "classes": [{
            "class": "Employee",
            "description": "公司員工資料",
            "properties": [
                {"name": "name", "dataType": ["text"], "description": "員工姓名"},
                {"name": "department", "dataType": ["text"], "description": "部門"},
                {"name": "position", "dataType": ["text"], "description": "職位"},
                {"name": "salary", "dataType": ["int"], "description": "薪資"},
                {"name": "hire_date", "dataType": ["text"], "description": "到職日期"},
                {"name": "content", "dataType": ["text"], "description": "完整描述"},
            ],
            "vectorizer": "text2vec-transformers",
            "moduleConfig": {
                "text2vec-transformers": {
                    "model": "sentence-transformers/all-MiniLM-L6-v2"
                }
            }
        }]
    }
    
    client.schema.create(schema)
    return True

# 批量導入資料
def import_employee_data():
    employees = [
        {
            "name": "張小明",
            "department": "技術部",
            "position": "軟體工程師", 
            "salary": 75000,
            "hire_date": "2023-04-01",
            "content": "張小明，技術部軟體工程師，薪資75000元，2023年4月1日到職，負責系統開發和維護工作"
        },
        # ... 更多員工資料
    ]
    
    for emp in employees:
        client.data_object.create(emp, "Employee")
    
    print(f"已導入 {len(employees)} 筆員工資料")
```

### 階段3：語意檢索
```python
def search_employees(query, limit=5):
    """根據查詢語意搜尋相關員工"""
    result = client.query \
        .get("Employee", ["name", "department", "position", "salary", "content"]) \
        .with_near_text({"concepts": [query]}) \
        .with_limit(limit) \
        .with_additional(["certainty", "distance"]) \
        .do()
    
    return result['data']['Get']['Employee']

# 測試語意搜尋
results = search_employees("技術部門薪資高的員工")
for emp in results:
    print(f"找到: {emp['name']} ({emp['position']}) - 薪資{emp['salary']}元")
```

### 階段4：餵給 AI 生成答案
```python
def query_ai_with_context(question, max_context_items=5):
    """使用檢索到的上下文查詢 AI"""
    
    # 1. 語意檢索相關資料
    search_results = search_employees(question, limit=max_context_items)
    
    # 2. 建構上下文
    context_data = []
    for item in search_results:
        context_data.append({
            "姓名": item['name'],
            "部門": item['department'],
            "職位": item['position'],
            "薪資": item['salary'],
            "描述": item['content']
        })
    
    # 3. 建構 AI 提示詞
    prompt = f"""你是專業的企業資料分析師，請根據以下檢索到的相關資料回答問題。

檢索到的相關員工資料：
{json.dumps(context_data, ensure_ascii=False, indent=2)}

使用者問題：{question}

請根據上述資料提供詳細且準確的分析回答：
1. 直接回答問題
2. 提供支持數據
3. 給出專業建議（如適用）
4. 使用繁體中文回答

回答："""
    
    # 4. 呼叫 DeepSeek API
    response = requests.post(
        'http://10.10.172.5:11434/api/generate',
        json={
            'model': 'deepseek-r1:14b',
            'prompt': prompt,
            'stream': False
        }
    )
    
    return {
        'question': question,
        'context_items': len(context_data),
        'ai_response': response.json()['response'],
        'source_data': context_data
    }

# 實際使用範例
result = query_ai_with_context("技術部最高薪資的員工是誰？")
print(f"問題: {result['question']}")
print(f"使用了 {result['context_items']} 筆相關資料")
print(f"AI 回答:\n{result['ai_response']}")
```

## 🚀 高級技巧

### 1. 混合檢索（Hybrid Search）
```python
def hybrid_search(query, alpha=0.5):
    """結合語意搜尋和關鍵字搜尋"""
    result = client.query \
        .get("Employee", ["name", "department", "position", "salary"]) \
        .with_hybrid(query, alpha=alpha) \
        .with_limit(10) \
        .do()
    
    return result['data']['Get']['Employee']
```

### 2. 多類型資料整合
```python
def comprehensive_search(question):
    """搜尋多種類型的資料（員工+專案）"""
    
    # 搜尋員工
    employees = search_employees(question, limit=3)
    
    # 搜尋專案
    projects = client.query \
        .get("Project", ["project_name", "status", "budget", "manager"]) \
        .with_near_text({"concepts": [question]}) \
        .with_limit(3) \
        .do()
    
    # 整合資料
    context = {
        "employees": employees,
        "projects": projects['data']['Get']['Project'] if projects['data']['Get'] else []
    }
    
    return context
```

### 3. 智能上下文篩選
```python
def filter_relevant_context(search_results, relevance_threshold=0.7):
    """根據相關性篩選上下文資料"""
    filtered = []
    
    for item in search_results:
        if '_additional' in item and 'certainty' in item['_additional']:
            certainty = item['_additional']['certainty']
            if certainty >= relevance_threshold:
                filtered.append(item)
    
    return filtered
```

## 📊 實際應用場景

### 場景1：人力資源查詢
```python
# 問題：「技術部薪資結構如何？」
def hr_analysis_demo():
    question = "技術部薪資結構如何？"
    
    # 專門搜尋技術部員工
    tech_employees = client.query \
        .get("Employee", ["name", "position", "salary", "hire_date"]) \
        .with_where({
            "path": ["department"],
            "operator": "Equal",
            "valueText": "技術部"
        }) \
        .do()
    
    # 建構詳細分析提示詞
    prompt = f"""請分析技術部的薪資結構：
    
技術部員工資料：
{json.dumps(tech_employees['data']['Get']['Employee'], ensure_ascii=False, indent=2)}

請提供：
1. 薪資分布分析
2. 職位與薪資關係
3. 競爭力評估
4. 優化建議
"""
    
    # ... 呼叫 AI 並返回結果
```

### 場景2：專案管理洞察
```python
def project_insights_demo():
    question = "目前專案的資源配置是否合理？"
    
    # 同時檢索專案和負責人資料
    projects_with_managers = client.query \
        .get("Project", ["project_name", "budget", "status"]) \
        .with_near_text({"concepts": ["進行中", "專案管理", "資源"]}) \
        .with_limit(5) \
        .do()
    
    # 構建綜合分析上下文
    # ... 詳細實作
```

## ⚡ 效能優化

### 1. 快取機制
```python
import redis

# Redis 快取
redis_client = redis.Redis(host='localhost', port=6379, db=0)

def cached_vector_search(query, cache_ttl=3600):
    """帶快取的向量搜尋"""
    cache_key = f"vector_search:{hash(query)}"
    
    # 檢查快取
    cached_result = redis_client.get(cache_key)
    if cached_result:
        return json.loads(cached_result)
    
    # 執行搜尋
    result = search_employees(query)
    
    # 存入快取
    redis_client.setex(cache_key, cache_ttl, json.dumps(result))
    
    return result
```

### 2. 批量處理
```python
def batch_vectorize(texts, batch_size=10):
    """批量向量化處理"""
    vectors = []
    
    for i in range(0, len(texts), batch_size):
        batch = texts[i:i + batch_size]
        batch_vectors = []
        
        for text in batch:
            vector = vectorize_data(text)
            batch_vectors.append(vector)
        
        vectors.extend(batch_vectors)
    
    return vectors
```

## 🎯 最佳實踐

### 1. 資料品質
- **結構化描述**：確保每筆資料都有完整的文字描述
- **關鍵字豐富**：在描述中包含可能的查詢關鍵字
- **定期更新**：保持向量資料庫與源資料同步

### 2. 查詢優化
- **多階段檢索**：先粗篩再精選相關資料
- **上下文限制**：控制餵給 AI 的資料量（建議 3-5 筆）
- **相關性篩選**：只使用高相關性的檢索結果

### 3. AI 提示詞設計
- **角色定義**：明確 AI 的專業角色
- **任務說明**：清楚說明要執行的分析任務
- **格式要求**：指定回答的結構和格式
- **語言指定**：明確要求使用繁體中文

## 🔮 進階應用

### 1. 多輪對話記憶
```python
class ConversationMemory:
    def __init__(self):
        self.history = []
    
    def add_exchange(self, question, answer, context):
        self.history.append({
            'question': question,
            'answer': answer, 
            'context': context,
            'timestamp': datetime.now()
        })
    
    def get_relevant_history(self, current_question):
        # 找出相關的歷史對話
        # 用於建構更智能的上下文
        pass
```

### 2. 自動資料更新
```python
def auto_sync_database():
    """自動同步 SQLite 到向量資料庫"""
    
    # 檢查 SQLite 更新時間
    # 重新向量化變更的資料
    # 更新 Weaviate 資料庫
    pass
```

### 3. 多模態支援
```python
def multimodal_analysis(text_query, image_data=None):
    """支援文字+圖片的綜合查詢"""
    
    # 結合文字向量和圖片向量
    # 提供更豐富的上下文
    pass
```

## 📈 監控和調優

### 效能指標
- **檢索精確度**：相關資料命中率
- **回應時間**：從查詢到答案的總時間
- **快取命中率**：重複查詢的快取效率
- **用戶滿意度**：答案品質評分

### 調優建議
1. **向量模型選擇**：根據資料特性選擇最適合的嵌入模型
2. **檢索參數調整**：調整相似性閾值和結果數量
3. **提示詞優化**：根據回答品質持續優化提示詞模板
4. **資料清理**：定期清理和更新向量資料庫

---

🎉 **通過這套完整的流程，您可以有效地將向量資料庫中的資料餵給 AI，實現智能化的企業資料查詢和分析！**
