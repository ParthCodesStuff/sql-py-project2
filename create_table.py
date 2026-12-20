import mysql.connector

pasw = input("Enter password to access database: ")

conn = mysql.connector.connect(
    host = "localhost",
    user = "root",
    password = pasw,
    database = "mydrive"
)

print("Password accepted!\n")

cursor = conn.cursor()
sql = """
    CREATE TABLE IF NOT EXISTS drivedata (
        id INT AUTO_INCREMENT PRIMARY KEY,
        name VARCHAR(100) NOT NULL,
        path VARCHAR(500) NOT NULL,
        data LONGBLOB NOT NULL,
        type VARCHAR(6) NOT NULL
    )"""
cursor.execute(sql)

print("Table created!")