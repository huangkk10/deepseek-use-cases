from flask import Flask, request, jsonify
from flask_cors import CORS
import sqlite3
import json

app = Flask(__name__)
CORS(app)  # 允許跨域請求

def get_db_connection():
    conn = sqlite3.connect('company.db')
    conn.row_factory = sqlite3.Row  # 返回字典格式
    return conn

@app.route('/health', methods=['GET'])
def health_check():
    return jsonify({"status": "ok", "message": "DeepSeek Database API is running"})

@app.route('/api/employees', methods=['GET'])
def get_all_employees():
    """獲取所有員工資料"""
    conn = get_db_connection()
    employees = conn.execute('SELECT * FROM employees').fetchall()
    conn.close()
    
    result = [dict(row) for row in employees]
    return jsonify(result)

@app.route('/api/employees/department/<department>', methods=['GET'])
def get_employees_by_department(department):
    """根據部門查詢員工"""
    conn = get_db_connection()
    employees = conn.execute(
        'SELECT * FROM employees WHERE department = ?', 
        (department,)
    ).fetchall()
    conn.close()
    
    result = [dict(row) for row in employees]
    return jsonify(result)

@app.route('/api/projects', methods=['GET'])
def get_all_projects():
    """獲取所有專案資料"""
    conn = get_db_connection()
    projects = conn.execute('''
        SELECT p.*, e.name as manager_name 
        FROM projects p 
        LEFT JOIN employees e ON p.manager_id = e.id
    ''').fetchall()
    conn.close()
    
    result = [dict(row) for row in projects]
    return jsonify(result)

@app.route('/api/query', methods=['POST'])
def natural_language_query():
    """自然語言查詢處理"""
    data = request.json
    question = data.get('question', '')
    
    conn = get_db_connection()
    
    # 簡單的自然語言處理
    if '技術部' in question and '員工' in question:
        employees = conn.execute(
            "SELECT name, position, salary FROM employees WHERE department = '技術部'"
        ).fetchall()
        result = [dict(row) for row in employees]
        response = {
            "question": question,
            "answer": f"技術部有 {len(result)} 位員工",
            "data": result
        }
    
    elif '專案' in question and '進行中' in question:
        projects = conn.execute(
            "SELECT project_name, budget FROM projects WHERE status = '進行中'"
        ).fetchall()
        result = [dict(row) for row in projects]
        response = {
            "question": question,
            "answer": f"目前有 {len(result)} 個進行中的專案",
            "data": result
        }
    
    elif '薪資' in question and ('最高' in question or '最多' in question):
        employee = conn.execute(
            "SELECT name, position, salary FROM employees ORDER BY salary DESC LIMIT 1"
        ).fetchone()
        result = dict(employee) if employee else {}
        response = {
            "question": question,
            "answer": f"薪資最高的員工是 {result.get('name', 'N/A')}，薪資 {result.get('salary', 0)} 元",
            "data": result
        }
    
    else:
        # 返回所有資料供 AI 分析
        employees = conn.execute('SELECT * FROM employees').fetchall()
        projects = conn.execute('SELECT * FROM projects').fetchall()
        response = {
            "question": question,
            "answer": "查詢到所有資料，請讓 AI 分析",
            "employees": [dict(row) for row in employees],
            "projects": [dict(row) for row in projects]
        }
    
    conn.close()
    return jsonify(response)

@app.route('/api/stats', methods=['GET'])
def get_statistics():
    """獲取統計資料"""
    conn = get_db_connection()
    
    # 部門統計
    dept_stats = conn.execute('''
        SELECT department, COUNT(*) as count, AVG(salary) as avg_salary
        FROM employees 
        GROUP BY department
    ''').fetchall()
    
    # 專案統計
    project_stats = conn.execute('''
        SELECT status, COUNT(*) as count, SUM(budget) as total_budget
        FROM projects 
        GROUP BY status
    ''').fetchall()
    
    conn.close()
    
    return jsonify({
        "departments": [dict(row) for row in dept_stats],
        "projects": [dict(row) for row in project_stats]
    })

@app.route('/api/deepseek/query', methods=['POST'])
def deepseek_integrated_query():
    """整合 DeepSeek AI 的查詢端點"""
    import requests
    
    data = request.json
    question = data.get('question', '')
    
    # 獲取資料庫資料
    conn = get_db_connection()
    employees = conn.execute('SELECT * FROM employees').fetchall()
    projects = conn.execute('SELECT * FROM projects').fetchall()
    conn.close()
    
    # 構建 DeepSeek 查詢
    db_data = {
        "employees": [dict(row) for row in employees],
        "projects": [dict(row) for row in projects]
    }
    
    prompt = f"""你是一個專業的資料庫分析助手，請用繁體中文回答所有問題。


    你是一個專業的資料庫分析助手，請用繁體中文回答所有問題。
    
    以下是公司資料庫的內容：
    {json.dumps(db_data, ensure_ascii=False, indent=2)}
    
    用戶問題：{question}
    
    請根據資料庫內容用繁體中文回答問題，提供詳細且有用的分析。回答時請：
    1. 直接回答問題
    2. 提供相關的數據支持
    3. 如果可能，給出更深入的分析和建議
    4. 使用繁體中文，不要使用英文
    """
    
    try:
        # 調用本地 DeepSeek API
        response = requests.post(
            "http://localhost:11434/api/generate",
            json={
                "model": "deepseek-r1:14b",
                "prompt": prompt,
                "stream": False
            },
            timeout=30
        )
        
        if response.status_code == 200:
            ai_result = response.json()
            return jsonify({
                "question": question,
                "ai_response": ai_result.get('response', ''),
                "database_data": db_data,
                "status": "success"
            })
        else:
            return jsonify({
                "question": question,
                "error": f"DeepSeek API 錯誤: {response.status_code}",
                "database_data": db_data,
                "status": "error"
            })
            
    except Exception as e:
        return jsonify({
            "question": question,
            "error": f"DeepSeek 整合錯誤: {str(e)}",
            "database_data": db_data,
            "status": "error"
        })

if __name__ == '__main__':
    print("DeepSeek Database API Starting...")
    print("API Endpoints:")
    print("   GET  /health                          - Health Check")
    print("   GET  /api/employees                    - All Employees")
    print("   GET  /api/employees/department/<dept>  - Employees by Department")
    print("   GET  /api/projects                     - All Projects")
    print("   POST /api/query                        - Natural Language Query")
    print("   POST /api/deepseek/query               - DeepSeek AI Integration")
    print("   GET  /api/stats                        - Statistics")
    print("Local Access: http://localhost:8888")
    print("External Access: http://10.10.172.5:8888")
    
    app.run(host='0.0.0.0', port=8888, debug=True)
