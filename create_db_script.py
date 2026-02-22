import MySQLdb
import sys

try:
    # Connect without specifying a database
    db = MySQLdb.connect(
        host="127.0.0.1",
        user="root",
        passwd="12345"
    )
    cursor = db.cursor()
    
    # Create the database
    cursor.execute("CREATE DATABASE IF NOT EXISTS student_achievement_platform")
    print("✅ Database 'student_achievement_platform' created or already exists.")
    
    db.close()
except Exception as e:
    print(f"❌ Error: {e}")
    sys.exit(1)
