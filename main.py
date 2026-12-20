import mysql.connector

pasw = input("Enter password to access database: ")

conn = mysql.connector.connect(
    host = "localhost",
    user = "root",
    password = pasw,
    database = "mydrive"
)

print("Password accepted!\n")
print("-----Welcome to MyDrive!-----")
sql = ""
choice = 0
cursor = conn.cursor()

def return_file_type(p:str):
    types = [".py",".java",".c",".jpg",".png",".md",".txt",".pptx",".docx",".pdf"]
    for type in types:
        if p.endswith(type):
            return type
    return None
def upload():
    path = input("Enter path of the file: ")
    name = input("Enter name of the file: ")
    file_type = return_file_type(path)

    if file_type == None:
        print("\nInvalid file type!")
        return

    name = name + file_type

    with open(path, "rb") as f:
        data = f.read()

    sql = "INSERT INTO drivedata (name, path, data, type) VALUES (%s, %s, %s, %s)"
    cursor.execute(sql,(name, path, data, file_type))
    conn.commit()

    print("\nUploaded " + name + " to MyDrive!")
def display_all():
    sql = "SELECT name FROM drivedata ORDER BY type"
    cursor.execute(sql)
    rows = cursor.fetchall()
    print("\nName")
    for row in rows:
        print(row[0])

while choice != 7:
    sql = ""
    print("\n1.Upload files to MyDrive")
    print("2.Download files to computer")
    print("3.Display all MyDrive files")
    print("4.Display all files of one type")
    print("5.Display number of files of each type")
    print("6.Delete files")
    print("7.Exit")
    choice = int(input("Enter choice: "))

    match choice:
        case 1:
            upload()
        case 2:
            print("Download")
        case 3:
            display_all()
        case 4:
            print("Display all type")
        case 5:
            print("Display total")
        case 6:
            print("Delete")
        case 7:
            print("\nExiting MyDrive...")
        case _:
            print("\nInvalid choice!")

cursor.close()
conn.close()