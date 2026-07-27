#!/usr/bin/env python3
"""
Diagnostic Script - Find the 500 Error
Run this to identify what's breaking
"""

import sys
import os

print("=" * 60)
print("🔍 DIAGNOSTIC REPORT - Finding Your 500 Error")
print("=" * 60)

# Test 1: Check Python version
print("\n1. Python Version Check")
print("-" * 60)
print(f"Python: {sys.version}")
print(f"✅ Python version OK" if sys.version_info >= (3, 7) else "❌ Python too old")

# Test 2: Check imports
print("\n2. Testing Imports")
print("-" * 60)

try:
    import fastapi
    print(f"✅ FastAPI: {fastapi.__version__}")
except ImportError as e:
    print(f"❌ FastAPI not installed: {e}")

try:
    import pydantic
    print(f"✅ Pydantic: {pydantic.__version__}")
except ImportError as e:
    print(f"❌ Pydantic not installed: {e}")

try:
    import requests
    print(f"✅ Requests: {requests.__version__}")
except ImportError as e:
    print(f"❌ Requests not installed: {e}")

try:
    import jinja2
    print(f"✅ Jinja2: {jinja2.__version__}")
except ImportError as e:
    print(f"❌ Jinja2 not installed: {e}")

# Test 3: Try importing your modules
print("\n3. Testing Your App Modules")
print("-" * 60)

# Change to your project directory if needed
# os.chdir('/path/to/your/project')

try:
    from app.database import get_connection, create_table
    print("✅ database.py imports OK")
    
    # Try creating table
    try:
        create_table()
        print("✅ Database table created")
    except Exception as e:
        print(f"❌ Database creation failed: {e}")
        
except ImportError as e:
    print(f"❌ database.py import failed: {e}")
    print("\nTrying alternate import...")
    try:
        from database import get_connection
        print("✅ database.py imports OK (direct import)")
    except ImportError as e2:
        print(f"❌ Both import methods failed: {e2}")

try:
    from app.schemas import Subscription
    print("✅ schemas.py imports OK")
    
    # Try creating a test subscription
    try:
        from datetime import date
        test_sub = Subscription(
            name="Test",
            cost=10.0,
            last_used=date.today(),
            frequency="monthly",
            category="Test"
        )
        print("✅ Subscription model works")
    except Exception as e:
        print(f"❌ Subscription model failed: {e}")
        
except ImportError as e:
    print(f"❌ schemas.py import failed: {e}")

try:
    from app.main import app
    print("✅ main.py imports OK")
except ImportError as e:
    print(f"❌ main.py import failed: {e}")
    import traceback
    print("\nFull error:")
    traceback.print_exc()

# Test 4: Check file structure
print("\n4. File Structure Check")
print("-" * 60)

expected_files = [
    "app/main.py",
    "app/schemas.py", 
    "app/database.py",
    "app/templates/dashboard.html",
    "app/templates/add_subscription.html",
    "app/templates/edit_subscription.html",
    "app/templates/ai_insights.html"
]

for file_path in expected_files:
    if os.path.exists(file_path):
        print(f"✅ {file_path}")
    else:
        print(f"❌ MISSING: {file_path}")

# Test 5: Check database
print("\n5. Database Check")
print("-" * 60)

if os.path.exists("subscriptions.db"):
    print(f"✅ Database exists: subscriptions.db")
    size = os.path.getsize("subscriptions.db")
    print(f"   Size: {size} bytes")
else:
    print("⚠️  Database doesn't exist yet (will be created)")

print("\n" + "=" * 60)
print("DIAGNOSTIC COMPLETE")
print("=" * 60)
print("\n📋 Next Steps:")
print("1. Look for ❌ marks above")
print("2. Fix any missing imports or files")
print("3. Share the error messages with me")
print("\n")