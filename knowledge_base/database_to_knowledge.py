#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
將 SQLite 資料庫轉換為 Dify 知識庫
"""

import sqlite3
import json
import os
from datetime import datetime

def export_database_to_knowledge_base():
    """將資料庫匯出為知識庫格式"""
    
    # 連接資料庫
    conn = sqlite3.connect('company.db')
    cursor = conn.cursor()
    
    # 獲取員工資料
    cursor.execute('SELECT * FROM employees')
    employees = cursor.fetchall()
    
    # 獲取專案資料
    cursor.execute('SELECT * FROM projects')
    projects = cursor.fetchall()
    
    conn.close()
    
    # 建立知識庫內容
    knowledge_content = generate_knowledge_content(employees, projects)
    
    # 儲存為不同格式
    save_as_text(knowledge_content)
    save_as_markdown(knowledge_content)
    save_as_json(employees, projects)
    
    print("知識庫檔案已建立完成！")
    return True

def generate_knowledge_content(employees, projects):
    """生成結構化的知識庫內容"""
    
    content = []
    
    # === 員工知識庫 ===
    content.append("# 公司員工資料庫\n")
    content.append("## 員工基本資料\n")
    
    # 按部門整理員工
    departments = {}
    for emp in employees:
        dept = emp[2]  # department
        if dept not in departments:
            departments[dept] = []
        departments[dept].append(emp)
    
    for dept_name, dept_employees in departments.items():
        content.append(f"### {dept_name}\n")
        
        for emp in dept_employees:
            emp_info = f"""
**{emp[1]}** ({emp[3]})
- 部門：{emp[2]}
- 職位：{emp[3]}
- 薪資：{emp[4]:,} 元
- 到職日期：{emp[5]}
- 電子郵件：{emp[6]}
- 員工編號：{emp[0]}

"""
            content.append(emp_info)
    
    # === 專案知識庫 ===
    content.append("\n## 公司專案資料\n")
    
    # 按狀態整理專案
    status_groups = {'進行中': [], '已完成': [], '規劃中': []}
    for proj in projects:
        status = proj[3]
        if status in status_groups:
            status_groups[status].append(proj)
    
    for status, proj_list in status_groups.items():
        if proj_list:
            content.append(f"### {status}專案\n")
            
            for proj in proj_list:
                # 找到專案經理姓名
                manager_name = "未指定"
                for emp in employees:
                    if emp[0] == proj[2]:  # manager_id
                        manager_name = emp[1]
                        break
                
                proj_info = f"""
**{proj[1]}**
- 專案狀態：{proj[3]}
- 專案經理：{manager_name}
- 預算：{proj[4]:,} 元
- 開始日期：{proj[5]}
- 專案編號：{proj[0]}

"""
                content.append(proj_info)
    
    # === 統計分析 ===
    content.append("\n## 統計分析資料\n")
    
    # 部門統計
    content.append("### 部門統計\n")
    for dept_name, dept_employees in departments.items():
        avg_salary = sum(emp[4] for emp in dept_employees) / len(dept_employees)
        content.append(f"- {dept_name}：{len(dept_employees)} 人，平均薪資 {avg_salary:,.0f} 元\n")
    
    # 薪資統計
    all_salaries = [emp[4] for emp in employees]
    content.append(f"\n### 薪資統計\n")
    content.append(f"- 最高薪資：{max(all_salaries):,} 元\n")
    content.append(f"- 最低薪資：{min(all_salaries):,} 元\n")
    content.append(f"- 平均薪資：{sum(all_salaries)/len(all_salaries):,.0f} 元\n")
    
    # 專案統計
    total_budget = sum(proj[4] for proj in projects)
    content.append(f"\n### 專案統計\n")
    content.append(f"- 專案總數：{len(projects)} 個\n")
    content.append(f"- 總預算：{total_budget:,} 元\n")
    content.append(f"- 進行中專案：{len(status_groups['進行中'])} 個\n")
    content.append(f"- 已完成專案：{len(status_groups['已完成'])} 個\n")
    
    return ''.join(content)

def save_as_text(content):
    """儲存為純文字格式（適合 Dify）"""
    with open('company_knowledge_base.txt', 'w', encoding='utf-8') as f:
        f.write(content)
    print("✅ 已建立: company_knowledge_base.txt")

def save_as_markdown(content):
    """儲存為 Markdown 格式"""
    with open('company_knowledge_base.md', 'w', encoding='utf-8') as f:
        f.write(content)
    print("✅ 已建立: company_knowledge_base.md")

def save_as_json(employees, projects):
    """儲存為 JSON 格式（結構化資料）"""
    
    # 轉換員工資料
    employees_data = []
    for emp in employees:
        employees_data.append({
            "id": emp[0],
            "name": emp[1],
            "department": emp[2],
            "position": emp[3],
            "salary": emp[4],
            "hire_date": emp[5],
            "email": emp[6]
        })
    
    # 轉換專案資料
    projects_data = []
    for proj in projects:
        projects_data.append({
            "id": proj[0],
            "project_name": proj[1],
            "manager_id": proj[2],
            "status": proj[3],
            "budget": proj[4],
            "start_date": proj[5]
        })
    
    knowledge_json = {
        "company_name": "範例公司",
        "export_date": datetime.now().isoformat(),
        "employees": employees_data,
        "projects": projects_data,
        "statistics": {
            "total_employees": len(employees_data),
            "total_projects": len(projects_data),
            "departments": list(set(emp["department"] for emp in employees_data))
        }
    }
    
    with open('company_knowledge_base.json', 'w', encoding='utf-8') as f:
        json.dump(knowledge_json, f, ensure_ascii=False, indent=2)
    print("✅ 已建立: company_knowledge_base.json")

def create_qa_dataset():
    """建立問答資料集（用於微調或訓練）"""
    
    # 連接資料庫獲取最新資料
    conn = sqlite3.connect('company.db')
    cursor = conn.cursor()
    
    cursor.execute('SELECT * FROM employees')
    employees = cursor.fetchall()
    
    cursor.execute('SELECT * FROM projects')
    projects = cursor.fetchall()
    
    conn.close()
    
    # 建立 Q&A 配對
    qa_pairs = []
    
    # 員工相關問答
    for emp in employees:
        qa_pairs.extend([
            {
                "question": f"{emp[1]}在哪個部門？",
                "answer": f"{emp[1]}在{emp[2]}工作。"
            },
            {
                "question": f"{emp[1]}的職位是什麼？",
                "answer": f"{emp[1]}的職位是{emp[3]}。"
            },
            {
                "question": f"{emp[1]}的薪資是多少？",
                "answer": f"{emp[1]}的薪資是{emp[4]:,}元。"
            }
        ])
    
    # 部門相關問答
    departments = {}
    for emp in employees:
        dept = emp[2]
        if dept not in departments:
            departments[dept] = []
        departments[dept].append(emp[1])
    
    for dept, members in departments.items():
        qa_pairs.append({
            "question": f"{dept}有哪些員工？",
            "answer": f"{dept}的員工有：" + "、".join(members) + "。"
        })
        
        qa_pairs.append({
            "question": f"{dept}有幾個人？",
            "answer": f"{dept}有{len(members)}個人。"
        })
    
    # 專案相關問答
    for proj in projects:
        qa_pairs.extend([
            {
                "question": f"{proj[1]}的狀態是什麼？",
                "answer": f"{proj[1]}目前的狀態是{proj[3]}。"
            },
            {
                "question": f"{proj[1]}的預算是多少？",
                "answer": f"{proj[1]}的預算是{proj[4]:,}元。"
            }
        ])
    
    # 儲存 Q&A 資料集
    with open('company_qa_dataset.json', 'w', encoding='utf-8') as f:
        json.dump(qa_pairs, f, ensure_ascii=False, indent=2)
    
    print(f"✅ 已建立: company_qa_dataset.json ({len(qa_pairs)} 個問答對)")
    return qa_pairs

if __name__ == "__main__":
    print("🚀 開始轉換資料庫為知識庫...")
    
    # 檢查資料庫是否存在
    if not os.path.exists('company.db'):
        print("❌ 找不到 company.db 檔案，請先執行 create_database_fixed.py")
        exit(1)
    
    # 匯出知識庫
    export_database_to_knowledge_base()
    
    # 建立問答資料集
    create_qa_dataset()
    
    print("\n🎉 知識庫轉換完成！")
    print("\n📁 建立的檔案：")
    print("   📄 company_knowledge_base.txt     - 純文字格式（適合 Dify）")
    print("   📄 company_knowledge_base.md      - Markdown 格式（適合閱讀）")
    print("   📄 company_knowledge_base.json    - JSON 格式（結構化資料）")
    print("   📄 company_qa_dataset.json       - 問答資料集（適合訓練）")
    print("\n💡 下一步：")
    print("   1. 將 .txt 檔案上傳到 Dify 知識庫")
    print("   2. 或使用 .json 檔案進行向量化")
    print("   3. 或使用 Q&A 資料集進行模型微調")
