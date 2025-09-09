import sqlite3
import json

def export_to_knowledge_base():
    """將資料庫轉換為知識庫格式"""
    
    # 連接資料庫
    conn = sqlite3.connect('company.db')
    cursor = conn.cursor()
    
    # 獲取資料
    cursor.execute('SELECT * FROM employees')
    employees = cursor.fetchall()
    
    cursor.execute('SELECT * FROM projects')
    projects = cursor.fetchall()
    
    conn.close()
    
    # 建立知識庫內容
    content = []
    content.append("# 公司員工與專案資料庫\n\n")
    
    # === 員工知識庫 ===
    content.append("## 員工資料\n")
    
    # 按部門分組
    departments = {}
    for emp in employees:
        dept = emp[2]  # department
        if dept not in departments:
            departments[dept] = []
        departments[dept].append(emp)
    
    for dept_name, dept_employees in departments.items():
        content.append(f"### {dept_name}部門\n")
        
        for emp in dept_employees:
            info = f"- **{emp[1]}**：職位是{emp[3]}，薪資{emp[4]:,}元，到職日期{emp[5]}，聯絡方式{emp[6]}\n"
            content.append(info)
        
        # 部門統計
        avg_salary = sum(e[4] for e in dept_employees) / len(dept_employees)
        content.append(f"- {dept_name}平均薪資：{avg_salary:,.0f}元，共{len(dept_employees)}人\n\n")
    
    # === 專案知識庫 ===
    content.append("## 專案資料\n")
    
    for proj in projects:
        # 找專案經理姓名
        manager_name = "未指定"
        for emp in employees:
            if emp[0] == proj[2]:  # manager_id
                manager_name = emp[1]
                break
        
        proj_info = f"- **{proj[1]}**：狀態{proj[3]}，預算{proj[4]:,}元，專案經理{manager_name}，開始日期{proj[5]}\n"
        content.append(proj_info)
    
    # === 統計資料 ===
    content.append("\n## 公司統計\n")
    content.append(f"- 員工總數：{len(employees)}人\n")
    content.append(f"- 專案總數：{len(projects)}個\n")
    content.append(f"- 部門數量：{len(departments)}個\n")
    
    total_budget = sum(p[4] for p in projects)
    content.append(f"- 專案總預算：{total_budget:,}元\n")
    
    # 儲存知識庫檔案
    knowledge_text = "".join(content)
    
    with open('company_knowledge.txt', 'w', encoding='utf-8') as f:
        f.write(knowledge_text)
    
    print("✅ 知識庫檔案已建立：company_knowledge.txt")
    print(f"📊 員工數：{len(employees)} | 專案數：{len(projects)} | 部門數：{len(departments)}")
    
    return knowledge_text

if __name__ == "__main__":
    export_to_knowledge_base()
