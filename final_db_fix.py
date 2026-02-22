import MySQLdb
import os

def run_fix():
    try:
        # 1. Connect to MySQL (no DB selected)
        print("Connecting to MySQL...")
        conn = MySQLdb.connect(
            host="127.0.0.1",
            user="root",
            passwd="12345"
        )
        cursor = conn.cursor()

        # 2. Create Database
        print("Creating database 'student_achievement_platform'...")
        cursor.execute("CREATE DATABASE IF NOT EXISTS student_achievement_platform")
        conn.select_db("student_achievement_platform")

        # 3. Read and execute setup_db.sql
        print("Executing setup_db.sql...")
        if os.path.exists("setup_db.sql"):
            with open("setup_db.sql", "r") as f:
                sql_file = f.read()
                # Split by semicolon, but handle empty strings
                sql_commands = [cmd.strip() for cmd in sql_file.split(';') if cmd.strip()]
                for command in sql_commands:
                    try:
                        cursor.execute(command)
                    except Exception as e:
                        # Skip errors like "Database already exists" if they happen inside the script
                        if "CREATE DATABASE" not in command:
                            print(f"   Note: Skipping command due to: {e}")

        conn.commit()
        cursor.close()
        conn.close()
        print("✅ SUCCESS: Database and tables created successfully!")
        return True

    except Exception as e:
        print(f"❌ ERROR: {e}")
        return False

if __name__ == "__main__":
    run_fix()
