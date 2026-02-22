import os
import django
from django.db import connection
from django.conf import settings

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

def verify_connection():
    print("🔍 Verifying Database Connection...")
    print(f"   Engine: {settings.DATABASES['default']['ENGINE']}")
    print(f"   Name: {settings.DATABASES['default']['NAME']}")
    
    try:
        with connection.cursor() as cursor:
            cursor.execute("SELECT 1")
            print("✅ Connection Successful!")
            
            # Check for tables
            # Note: SHOW TABLES is MySQL specific. 
            if 'mysql' in settings.DATABASES['default']['ENGINE']:
                cursor.execute("SHOW TABLES")
                tables = cursor.fetchall()
                found_tables = [t[0] for t in tables]
                print(f"   Found {len(tables)} tables.")
                
                # Check specific tables
                required_tables = ['students', 'categories', 'achievements', 'users']
                missing = [t for t in required_tables if t not in found_tables]
                
                if missing:
                    print(f"⚠️ Missing required tables (might need to run migrations or sql script): {missing}")
                else:
                    print("✅ All required tables found.")
            else:
                print("   Skipping table check (not MySQL).")
                
    except Exception as e:
        print(f"❌ Connection Failed: {e}")
        print("\nIf you haven't created the database yet, verify your MySQL credentials in config/settings.py")
        print("and run the 'setup_db.sql' script using your MySQL client.")

if __name__ == "__main__":
    verify_connection()
