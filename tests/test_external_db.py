#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
DeepSeek 外部資料庫整合測試腳本
測試 DeepSeek AI 與外部資料庫的連接和查詢功能
"""

import requests
import json
import time

# 配置
DEEPSEEK_HOST = "10.10.172.5:11434"
DATABASE_API_HOST = "10.252.170.171:8888"

def test_database_api():
    """測試外部資料庫 API 連接"""
    print("🔍 測試資料庫 API 連接...")
    
    try:
        # 健康檢查
        response = requests.get(f"http://{DATABASE_API_HOST}/health", timeout=10)
        if response.status_code == 200:
            print("✅ 資料庫 API 連接成功")
            print(f"   回應: {response.json()}")
            return True
        else:
            print(f"❌ 資料庫 API 回應錯誤: {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ 資料庫 API 連接失敗: {e}")
        return False

def get_employee_data():
    """從外部資料庫獲取員工資料"""
    try:
        response = requests.get(f"http://{DATABASE_API_HOST}/api/employees", timeout=10)
        if response.status_code == 200:
            return response.json()
        return None
    except Exception as e:
        print(f"❌ 獲取員工資料失敗: {e}")
        return None

def test_deepseek_integration():
    """測試 DeepSeek 與外部資料庫的整合"""
    print("🤖 測試 DeepSeek 整合...")
    
    # 1. 獲取資料庫資料
    employee_data = get_employee_data()
    if not employee_data:
        print("❌ 無法獲取員工資料")
        return False
    
    print(f"✅ 成功獲取 {len(employee_data)} 筆員工資料")
    
    # 2. 構建 DeepSeek 查詢
    prompt = f"""
    以下是公司員工資料庫的內容：
    {json.dumps(employee_data, ensure_ascii=False, indent=2)}
    
    請回答：技術部有哪些員工？請列出姓名和職位。
    """
    
    try:
        # 3. 調用 DeepSeek API
        deepseek_response = requests.post(
            f"http://{DEEPSEEK_HOST}/api/generate",
            json={
                "model": "deepseek-r1:14b",
                "prompt": prompt,
                "stream": False
            },
            timeout=30
        )
        
        if deepseek_response.status_code == 200:
            result = deepseek_response.json()
            print("✅ DeepSeek 回應成功")
            print("🎯 AI 分析結果:")
            print("-" * 50)
            print(result.get('response', '無回應'))
            print("-" * 50)
            return True
        else:
            print(f"❌ DeepSeek API 錯誤: {deepseek_response.status_code}")
            return False
            
    except Exception as e:
        print(f"❌ DeepSeek 整合失敗: {e}")
        return False

def test_natural_language_query():
    """測試自然語言查詢端點"""
    print("💬 測試自然語言查詢...")
    
    try:
        query_data = {"question": "技術部有哪些員工？"}
        response = requests.post(
            f"http://{DATABASE_API_HOST}/api/query",
            json=query_data,
            timeout=10
        )
        
        if response.status_code == 200:
            result = response.json()
            print("✅ 自然語言查詢成功")
            print(f"   問題: {result.get('question')}")
            print(f"   回答: {result.get('answer')}")
            print(f"   資料筆數: {len(result.get('data', []))}")
            return True
        else:
            print(f"❌ 自然語言查詢失敗: {response.status_code}")
            return False
            
    except Exception as e:
        print(f"❌ 自然語言查詢錯誤: {e}")
        return False

def main():
    """主測試流程"""
    print("🚀 DeepSeek 外部資料庫整合測試")
    print("=" * 60)
    
    # 測試步驟
    tests = [
        ("資料庫 API 連接", test_database_api),
        ("自然語言查詢", test_natural_language_query),
        ("DeepSeek 整合", test_deepseek_integration),
    ]
    
    results = []
    for test_name, test_func in tests:
        print(f"\n📋 執行測試: {test_name}")
        result = test_func()
        results.append((test_name, result))
        time.sleep(1)  # 間隔
    
    # 總結
    print("\n" + "=" * 60)
    print("📊 測試結果總結:")
    success_count = 0
    for test_name, result in results:
        status = "✅ 通過" if result else "❌ 失敗"
        print(f"   {test_name}: {status}")
        if result:
            success_count += 1
    
    print(f"\n🎯 整體結果: {success_count}/{len(results)} 測試通過")
    
    if success_count == len(results):
        print("🎉 所有測試通過！外部資料庫整合成功！")
    else:
        print("⚠️  部分測試失敗，請檢查配置和網絡連接")

if __name__ == "__main__":
    main()
