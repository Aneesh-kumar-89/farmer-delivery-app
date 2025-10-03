#!/usr/bin/env python3
"""
Test the code structure without importing database-dependent modules
"""

import sys
import os
import ast

def check_file_syntax(filepath):
    """Check if a Python file has valid syntax"""
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            source = f.read()
        ast.parse(source)
        return True, None
    except SyntaxError as e:
        return False, f"Syntax error: {e}"
    except Exception as e:
        return False, f"Error reading file: {e}"

def test_file_structure():
    """Test all Python files for syntax errors"""
    print("Testing file structure and syntax...")
    
    app_dir = os.path.join(os.path.dirname(__file__), 'app')
    
    # List of files to check
    files_to_check = [
        'app/main.py',
        'app/config.py', 
        'app/database.py',
        'app/auth.py',
        'app/schemas.py',
        'app/models/__init__.py',
        'app/models/user.py',
        'app/models/product.py',
        'app/models/order.py',
        'app/models/delivery.py',
        'app/routers/__init__.py',
        'app/routers/auth.py',
        'app/routers/farmers.py',
        'app/routers/customers.py',
        'app/routers/delivery.py',
        'app/routers/admin.py',
    ]
    
    results = []
    for file_path in files_to_check:
        full_path = os.path.join(os.path.dirname(__file__), file_path)
        if os.path.exists(full_path):
            valid, error = check_file_syntax(full_path)
            results.append((file_path, valid, error))
            status = "OK" if valid else "ERROR"
            print(f"  {file_path}: {status}")
            if error:
                print(f"    {error}")
        else:
            print(f"  {file_path}: MISSING")
            results.append((file_path, False, "File not found"))
    
    return results

def check_project_structure():
    """Check if all required directories and files exist"""
    print("\nChecking project structure...")
    
    base_dir = os.path.dirname(__file__)
    
    required_structure = [
        'app/',
        'app/models/',
        'app/routers/',
        'requirements.txt',
        'Dockerfile',
    ]
    
    for item in required_structure:
        path = os.path.join(base_dir, item)
        exists = os.path.exists(path)
        status = "EXISTS" if exists else "MISSING"
        print(f"  {item}: {status}")

def main():
    print("Backend Code Structure Validation")
    print("=" * 40)
    
    # Test file structure
    results = test_file_structure()
    
    # Check project structure
    check_project_structure()
    
    # Summary
    print("\nSummary:")
    print("=" * 40)
    
    total_files = len(results)
    valid_files = sum(1 for _, valid, _ in results if valid)
    
    print(f"Files checked: {total_files}")
    print(f"Valid syntax: {valid_files}")
    print(f"Errors: {total_files - valid_files}")
    
    if valid_files == total_files:
        print("\nSUCCESS: All files have valid syntax!")
        print("The backend code structure is ready for deployment.")
    else:
        print("\nWARNING: Some files have syntax errors.")
        print("Please fix the errors before deploying.")
    
    return valid_files == total_files

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
