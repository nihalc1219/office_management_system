import mysql.connector

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="nihal1219"
)

cursor = conn.cursor()

cursor.execute("DROP USER IF EXISTS 'django_user'@'localhost'")
cursor.execute("CREATE USER 'django_user'@'localhost' IDENTIFIED BY 'django_user_password'")
cursor.execute("GRANT ALL PRIVILEGES ON hr_office_db.* TO 'django_user'@'localhost'")
cursor.execute("FLUSH PRIVILEGES")

print("✓ Django user created successfully!")

cursor.close()
conn.close()