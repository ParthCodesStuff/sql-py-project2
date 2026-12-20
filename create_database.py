import mysql.connector

pasw = input("Enter password to access database: ")

conn = mysql.connector.connect(
    host = "localhost",
    user = "root",
    password = pasw
)

print("Password accepted!\n")

cursor = conn.cursor()
sql = "CREATE DATABASE IF NOT EXISTS mydrive"
cursor.execute(sql)

print("Database created!")