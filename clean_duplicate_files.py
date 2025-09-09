#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
清理專案根目錄中的重複檔案
這些檔案已經被複製到對應的分類資料夾中
"""

import os
import shutil

def clean_root_directory():
    """清理根目錄中已經移動到分類資料夾的重複檔案"""
    
    # 要清理的檔案列表 (已確認存在於分類資料夾中)
    files_to_remove = [
        # Database 檔案 (已移到 database/)
        'create_database_deepseek.py',
        'create_database_fixed.py',
        
        # API 檔案 (已移到 api/)
        'database_api_chinese.py',
        'database_api_deepseek.py', 
        'database_api_fixed.py',
        
        # Knowledge Base 檔案 (已移到 knowledge_base/)
        'create_knowledge.py',
        'database_to_knowledge.py',
        
        # Test 檔案 (已移到 tests/)
        'test_chinese_response.py',
        'test_external_db.py',
        
        # Documentation 檔案 (已移到 docs/)
        'knowledge_base_solution.md',
        'vector_database_update.md',
    ]
    
    # 要保留的檔案
    files_to_keep = [
        'company.db',           # SQLite 資料庫檔案 (共用)
        'README.md',           # 主要說明檔案
        '.gitignore',          # Git 配置
        '.git/',               # Git 版本控制
        '.github/',            # GitHub 配置
        '__pycache__/',        # Python 快取 (可清理)
        '.pytest_cache/',      # Pytest 快取 (可清理)
    ]
    
    print("🧹 開始清理根目錄重複檔案...")
    print(f"📍 工作目錄: {os.getcwd()}")
    
    removed_count = 0
    
    for filename in files_to_remove:
        if os.path.exists(filename):
            try:
                # 確認檔案已存在於目標資料夾
                target_path = get_target_path(filename)
                if target_path and os.path.exists(target_path):
                    os.remove(filename)
                    print(f"✅ 已刪除: {filename} (已存在於 {target_path})")
                    removed_count += 1
                else:
                    print(f"⚠️  跳過: {filename} (目標檔案不存在)")
            except Exception as e:
                print(f"❌ 刪除失敗: {filename} - {e}")
        else:
            print(f"ℹ️  不存在: {filename}")
    
    print(f"\n🎉 清理完成！共移除 {removed_count} 個重複檔案")
    
    # 清理快取資料夾 (可選)
    clean_cache_directories()
    
    # 顯示最終的根目錄結構
    show_final_structure()

def get_target_path(filename):
    """獲取檔案在分類資料夾中的目標路徑"""
    mapping = {
        # Database 檔案
        'create_database_deepseek.py': 'database/create_database_deepseek.py',
        'create_database_fixed.py': 'database/create_database_fixed.py',
        
        # API 檔案
        'database_api_chinese.py': 'api/database_api_chinese.py',
        'database_api_deepseek.py': 'api/database_api_deepseek.py',
        'database_api_fixed.py': 'api/database_api_fixed.py',
        
        # Knowledge Base 檔案
        'create_knowledge.py': 'knowledge_base/create_knowledge.py',
        'database_to_knowledge.py': 'knowledge_base/database_to_knowledge.py',
        
        # Test 檔案
        'test_chinese_response.py': 'tests/test_chinese_response.py',
        'test_external_db.py': 'tests/test_external_db.py',
        
        # Documentation 檔案
        'knowledge_base_solution.md': 'docs/knowledge_base_solution.md',
        'vector_database_update.md': 'docs/vector_database_update.md',
    }
    
    return mapping.get(filename)

def clean_cache_directories():
    """清理快取資料夾"""
    cache_dirs = ['__pycache__', '.pytest_cache']
    
    for cache_dir in cache_dirs:
        if os.path.exists(cache_dir):
            try:
                shutil.rmtree(cache_dir)
                print(f"🗑️  已清理快取: {cache_dir}/")
            except Exception as e:
                print(f"⚠️  清理快取失敗: {cache_dir} - {e}")

def show_final_structure():
    """顯示清理後的根目錄結構"""
    print("\n📁 清理後的根目錄結構:")
    
    for item in sorted(os.listdir('.')):
        if os.path.isdir(item):
            print(f"   📂 {item}/")
        else:
            print(f"   📄 {item}")

def verify_target_files():
    """驗證目標檔案是否都存在於分類資料夾中"""
    print("🔍 驗證分類資料夾中的檔案...")
    
    required_files = [
        'database/create_database_fixed.py',
        'database/create_database_deepseek.py',
        'api/database_api_fixed.py',
        'api/database_api_chinese.py',
        'api/database_api_deepseek.py',
        'knowledge_base/create_knowledge.py',
        'knowledge_base/database_to_knowledge.py',
        'tests/test_chinese_response.py',
        'tests/test_external_db.py',
        'docs/knowledge_base_solution.md',
        'docs/vector_database_update.md',
    ]
    
    all_exist = True
    for file_path in required_files:
        if os.path.exists(file_path):
            print(f"✅ {file_path}")
        else:
            print(f"❌ {file_path} - 檔案不存在！")
            all_exist = False
    
    return all_exist

if __name__ == "__main__":
    print("🚀 DeepSeek 專案根目錄清理工具")
    print("=" * 50)
    
    # 確認當前工作目錄
    if not os.path.exists('company.db'):
        print("❌ 錯誤：找不到 company.db，請確認在正確的專案目錄中執行")
        exit(1)
    
    # 驗證目標檔案
    if not verify_target_files():
        print("❌ 錯誤：部分檔案尚未正確移動到分類資料夾中")
        print("請先確認所有檔案都已正確複製到對應的資料夾")
        exit(1)
    
    # 執行清理
    clean_root_directory()
    
    print("\n💡 清理完成！現在專案結構更加清晰:")
    print("   📂 database/     - 資料庫管理")
    print("   📂 api/          - API 服務") 
    print("   📂 knowledge_base/ - 知識庫轉換")
    print("   📂 tests/        - 測試框架")
    print("   📂 docs/         - 專案文檔")
    print("   📄 company.db    - SQLite 資料庫")
    print("   📄 README.md     - 主要說明檔案")
