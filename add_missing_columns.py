import MySQLdb
import os

def run_fix():
    try:
        # Connect to MySQL
        print("Connecting to MySQL...")
        conn = MySQLdb.connect(
            host="127.0.0.1",
            user="root",
            passwd="12345",
            db="student_achievement_platform"
        )
        cursor = conn.cursor()

        # Add missing columns to 'students' table
        print("Adding 'attendance_percentage' column...")
        try:
            cursor.execute("ALTER TABLE students ADD COLUMN attendance_percentage DOUBLE DEFAULT 0.0")
        except Exception as e:
            print(f"   Note: 'attendance_percentage' might already exist or error: {e}")

        print("Adding 'performance_score' column...")
        try:
            cursor.execute("ALTER TABLE students ADD COLUMN performance_score VARCHAR(50) DEFAULT NULL")
        except Exception as e:
            print(f"   Note: 'performance_score' might already exist or error: {e}")

        conn.commit()
        cursor.close()
        conn.close()
        print("✅ SUCCESS: Database fixed!")
        return True

    except Exception as e:
        print(f"❌ ERROR: {e}")
        return False

if __name__ == "__main__":
    run_fix()
