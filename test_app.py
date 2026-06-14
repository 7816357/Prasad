#!/usr/bin/env python3
"""
Simple test script to validate the UI/UX Auto Reviewer application
"""

import os
import sys

def test_imports():
    """Test if all required modules can be imported"""
    try:
        from app import create_app
        from app.models import User, Review
        from app.utils import analyze_ui, highlight_issues
        print("✓ All imports successful")
        return True
    except ImportError as e:
        print(f"✗ Import error: {e}")
        return False

def test_app_creation():
    """Test if Flask app can be created"""
    try:
        from app import create_app
        app = create_app()
        print("✓ Flask app creation successful")
        return True
    except Exception as e:
        print(f"✗ App creation error: {e}")
        return False

def test_config():
    """Test configuration loading"""
    try:
        from config import Config
        config = Config()
        print("✓ Configuration loading successful")
        return True
    except Exception as e:
        print(f"✗ Configuration error: {e}")
        return False

def test_directories():
    """Test if required directories exist"""
    required_dirs = ['app', 'app/templates', 'app/static', 'uploads']
    missing_dirs = []

    for dir_path in required_dirs:
        if not os.path.exists(dir_path):
            missing_dirs.append(dir_path)

    if missing_dirs:
        print(f"✗ Missing directories: {missing_dirs}")
        return False
    else:
        print("✓ All required directories exist")
        return True

def main():
    """Run all tests"""
    print("Running UI/UX Auto Reviewer validation tests...\n")

    tests = [
        test_directories,
        test_config,
        test_imports,
        test_app_creation,
    ]

    passed = 0
    total = len(tests)

    for test in tests:
        if test():
            passed += 1
        print()

    print(f"Results: {passed}/{total} tests passed")

    if passed == total:
        print("🎉 All tests passed! The application is ready to run.")
        print("\nNext steps:")
        print("1. Install dependencies: pip install -r requirements.txt")
        print("2. Set up MySQL database")
        print("3. Run database initialization: python init_db.py")
        print("4. Start the application: python run.py")
    else:
        print("❌ Some tests failed. Please check the errors above.")

    return passed == total

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)