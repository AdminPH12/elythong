import mysql.connector # type: ignore

try:
    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="",   # default XAMPP password is empty
        database="elythong_repair"
    )

    if conn.is_connected():
        print("✅ Connected to MySQL database")

    cursor = conn.cursor()

    # Test query
    cursor.execute("SHOW TABLES")
    tables = cursor.fetchall()

    print("📂 Tables in database:")
    for table in tables:
        print(table[0])

except mysql.connector.Error as e:
    print("❌ Error:", e)

finally:
    if 'conn' in locals() and conn.is_connected():
        cursor.close()
        conn.close()
        print("🔌 Connection closed")