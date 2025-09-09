#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
在 DeepSeek 主機上建立 SQLite 資料庫
路徑: C:\\Users\\svd\\codes\\database_test
"""

import sqlite3
import os

def create_database():
    """建立 SQLite 資料庫和表格"""
    # 確保目錄存在
    db_path = "company.db"
    
    # 建立資料庫連接
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    # 建立員工表格
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS employees (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            department TEXT NOT NULL,
            position TEXT NOT NULL,
            salary INTEGER NOT NULL,
            hire_date TEXT NOT NULL,
            email TEXT
        )
    ''')
    
    # 建立專案表格
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS projects (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            project_name TEXT NOT NULL,
            manager_id INTEGER,
            status TEXT NOT NULL,
            budget INTEGER NOT NULL,
            start_date TEXT NOT NULL,
            FOREIGN KEY (manager_id) REFERENCES employees (id)
        )
    ''')
    
    # 清空現有資料（如果有的話）
    cursor.execute('DELETE FROM employees')
    cursor.execute('DELETE FROM projects')
    
    # 插入員工資料
    employees_data = [
        ('張小明', '技術部', '軟體工程師', 75000, '2023-01-15', 'zhang@company.com'),
        ('李美華', '技術部', '資深工程師', 95000, '2022-03-10', 'li@company.com'),
        ('王大成', '業務部', '業務經理', 85000, '2022-06-01', 'wang@company.com'),
        ('陳雅玲', '人資部', '人資專員', 65000, '2023-02-20', 'chen@company.com'),
        ('林志豪', '技術部', '技術主管', 120000, '2021-08-15', 'lin@company.com'),
        ('黃淑芬', '財務部', '會計師', 70000, '2022-11-05', 'huang@company.com'),
        ('劉建國', '業務部', '業務專員', 60000, '2023-04-12', 'liu@company.com'),
        ('吳佩君', '行政部', '行政助理', 45000, '2023-05-01', 'wu@company.com')
    ]
    
    cursor.executemany('''
        INSERT INTO employees (name, department, position, salary, hire_date, email)
        VALUES (?, ?, ?, ?, ?, ?)
    ''', employees_data)
    
    # 插入專案資料
    projects_data = [
        ('ERP系統升級', 5, '進行中', 1500000, '2024-01-01'),
        ('客戶管理系統', 2, '已完成', 800000, '2023-06-01'),
        ('行動APP開發', 1, '進行中', 1200000, '2024-02-15'),
        ('資安強化專案', 5, '規劃中', 600000, '2024-03-01')
    ]
    
    cursor.executemany('''
        INSERT INTO projects (project_name, manager_id, status, budget, start_date)
        VALUES (?, ?, ?, ?, ?)
    ''', projects_data)
    
    # 提交變更
    conn.commit()
    
    # 驗證資料
    cursor.execute('SELECT COUNT(*) FROM employees')
    emp_count = cursor.fetchone()[0]
    
    cursor.execute('SELECT COUNT(*) FROM projects')
    proj_count = cursor.fetchone()[0]
    
    print("Database created successfully!")
    print(f"Employee records: {emp_count}")
    print(f"Project records: {proj_count}")
    print(f"Database file: {os.path.abspath(db_path)}")
    
    # 關閉連接
    conn.close()
    
    return True

if __name__ == "__main__":
    print("Creating database on DeepSeek host...")
    create_database()
