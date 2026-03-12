import pymysql
try:
    conn = pymysql.connect(host='127.0.0.1', port=3307, user='root', password='', db='backend_fmr')
    print("Connection successful")
    with conn.cursor() as cursor:
        cursor.execute("SHOW TABLES")
        print("Tables:", cursor.fetchall())
        cursor.execute("SELECT * FROM doctor_profiles")
        print("Doctor Profiles:", cursor.fetchall())
    conn.close()
except Exception as e:
    print(f"Connection failed: {e}")
