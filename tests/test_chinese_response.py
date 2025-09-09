#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
測試中文回應的簡單示例
"""

import json

# 模擬資料庫資料
employees_data = [
    {"id": 1, "name": "張小明", "department": "技術部", "position": "軟體工程師", "salary": 75000},
    {"id": 2, "name": "李美華", "department": "技術部", "position": "資深工程師", "salary": 95000},
    {"id": 3, "name": "林志豪", "department": "技術部", "position": "技術主管", "salary": 120000},
    {"id": 4, "name": "王大成", "department": "業務部", "position": "業務經理", "salary": 85000},
    {"id": 5, "name": "陳雅玲", "department": "人資部", "position": "人資專員", "salary": 65000}
]

projects_data = [
    {"id": 1, "project_name": "ERP系統升級", "manager_id": 3, "status": "進行中", "budget": 1500000},
    {"id": 2, "project_name": "客戶管理系統", "manager_id": 2, "status": "已完成", "budget": 800000},
    {"id": 3, "project_name": "行動APP開發", "manager_id": 1, "status": "進行中", "budget": 1200000}
]

def mock_deepseek_response(question, db_data):
    """
    模擬 DeepSeek 的中文回應
    """
    
    # 根據問題類型給出不同的回應
    if "技術部" in question and "員工" in question:
        tech_employees = [emp for emp in db_data["employees"] if emp["department"] == "技術部"]
        
        response = f"""根據資料庫分析，技術部目前有 {len(tech_employees)} 位員工：

📋 **技術部員工清單：**
"""
        for emp in tech_employees:
            response += f"""
• **{emp['name']}** - {emp['position']}
  💰 薪資：{emp['salary']:,} 元"""
        
        response += f"""

📊 **部門統計分析：**
• 平均薪資：{sum(emp['salary'] for emp in tech_employees) // len(tech_employees):,} 元
• 職位分布：軟體工程師、資深工程師、技術主管
• 薪資範圍：{min(emp['salary'] for emp in tech_employees):,} - {max(emp['salary'] for emp in tech_employees):,} 元

💡 **建議：**
技術部薪資結構合理，有清楚的晉升階梯。建議持續投資於員工技術培訓以提升團隊競爭力。"""
        
        return response
    
    elif "專案" in question:
        response = f"""📋 **公司專案概況：**

目前共有 {len(db_data['projects'])} 個專案：
"""
        for proj in db_data["projects"]:
            status_icon = "🟢" if proj["status"] == "進行中" else "✅" if proj["status"] == "已完成" else "🟡"
            response += f"""
{status_icon} **{proj['project_name']}**
  📊 狀態：{proj['status']}
  💰 預算：{proj['budget']:,} 元"""
        
        total_budget = sum(proj['budget'] for proj in db_data['projects'])
        active_projects = [p for p in db_data['projects'] if p['status'] == '進行中']
        
        response += f"""

📊 **專案統計：**
• 總預算：{total_budget:,} 元
• 進行中專案：{len(active_projects)} 個
• 已完成專案：{len([p for p in db_data['projects'] if p['status'] == '已完成'])} 個"""
        
        return response
    
    else:
        return f"""您好！我是專業的資料庫分析助手，我已經分析了您的公司資料。

📊 **資料庫概況：**
• 員工總數：{len(db_data['employees'])} 人
• 專案總數：{len(db_data['projects'])} 個
• 部門數量：{len(set(emp['department'] for emp in db_data['employees']))} 個

🔍 **您可以詢問：**
• "技術部有哪些員工？"
• "目前有什麼專案？"
• "薪資最高的員工是誰？"
• "哪個部門人數最多？"

請告訴我您想了解什麼，我會用繁體中文為您詳細分析！"""

def test_chinese_responses():
    """測試不同問題的中文回應"""
    
    db_data = {
        "employees": employees_data,
        "projects": projects_data
    }
    
    questions = [
        "技術部有哪些員工？",
        "目前有什麼專案？",
        "公司概況如何？"
    ]
    
    print("🤖 DeepSeek 中文回應測試\n" + "="*50)
    
    for i, question in enumerate(questions, 1):
        print(f"\n❓ **問題 {i}：** {question}")
        print("-" * 40)
        
        response = mock_deepseek_response(question, db_data)
        print(response)
        print("\n" + "="*50)

if __name__ == "__main__":
    test_chinese_responses()
