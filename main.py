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

#Tools
def return_file_type(p:str):
    types = [".py",".java",".c",".html",".jpg",".png",".md",".txt",".pptx",".docx",".pdf"]
    for type in types:
        if p.endswith(type):
            return type
    return None

def check_existence(name:str):
    sql = "SELECT name FROM drivedata WHERE name = %s"
    cursor.execute(sql,(name,))
    check = cursor.fetchone()

    if check == None: return False
    else: return True

#Feture 1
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

#Feature 2
def download():
    name = input("\nEnter name of file (eg - test.java): ")
    if(not check_existence(name)):
        print(name + " does not exist!")
        return

    sql = "SELECT data FROM drivedata WHERE name = %s"
    cursor.execute(sql, (name,))
    data = cursor.fetchone()

    with open(name, "wb") as f:
        f.write(data[0])
    print("Downloaded " + name + " to your computer!")

#Feature 3
def display_all():
    sql = "SELECT name FROM drivedata ORDER BY type"
    cursor.execute(sql)
    rows = cursor.fetchall()
    print("\nName")
    for row in rows:
        print(row[0])

#Feature 4
def display_one_type():
    ext = input("\nEnter extention (eg - .py, .pdf): ")
    sql = "SELECT name FROM drivedata WHERE type = %s"
    cursor.execute(sql, (ext,))
    rows = cursor.fetchall()
    print("Files with extention [" + ext + "]:")
    for row in rows:
        print(row[0])

#Feature 5
def display_count():
    sql = "SELECT type, COUNT(id) FROM drivedata GROUP BY type ORDER BY type"
    cursor.execute(sql)
    rows = cursor.fetchall()
    print("\nType\tCount")
    for row in rows:
        print(row[0] + "\t" + str(row[1]))

#Feature 6
def delete():
    name = input("\nEnter name of file (eg - test.java): ")
    if(not check_existence(name)):
        print(name + " does not exist!")
        return
    
    yn = input("Confirm deletion of " + name + " (y/n): ")
    if yn.lower() != 'y':
        print("Deletion cancelled!")
        return

    sql = "DELETE FROM drivedata WHERE name = %s"
    cursor.execute(sql, (name,))
    conn.commit()
    print("Deleted " + name + " forever!")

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
            download()
        case 3:
            display_all()
        case 4:
            display_one_type()
        case 5:
            display_count()
        case 6:
            delete()
        case 7:
            print("\nExiting MyDrive...")
        case _:
            print("\nInvalid choice!")

cursor.close()
conn.close()