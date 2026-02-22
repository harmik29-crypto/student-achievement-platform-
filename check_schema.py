import MySQLdb

def check_schema():
    try:
        conn = MySQLdb.connect(
            host="127.0.0.1",
            user="root",
            passwd="12345",
            db="student_achievement_platform"
        )
        cursor = conn.cursor()

        tables = ['students', 'categories', 'achievements', 'users']
        for table in tables:
            print(f"\n--- Schema for table: {table} ---")
            try:
                cursor.execute(f"DESCRIBE {table}")
                columns = cursor.fetchall()
                for col in columns:
                    print(col)
            except Exception as e:
                print(f"Error checking table {table}: {e}")

        cursor.close()
        conn.close()
    except Exception as e:
        print(f"ERROR: {e}")

if __name__ == "__main__":
    check_schema()
