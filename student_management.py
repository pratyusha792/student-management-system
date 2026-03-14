import sqlite3

# connect to database
conn = sqlite3.connect("students.db")
cursor = conn.cursor()

# create table
cursor.execute("""
CREATE TABLE IF NOT EXISTS students(
    id INTEGER PRIMARY KEY,
    name TEXT,
    department TEXT,
    email TEXT
)
""")

# add student
def add_student():
    id = input("Enter Student ID: ")
    name = input("Enter Name: ")
    dept = input("Enter Department: ")
    email = input("Enter Email: ")

    cursor.execute(
        "INSERT INTO students VALUES(?,?,?,?)",
        (id, name, dept, email)
    )

    conn.commit()
    print("Student added successfully!")

# view students
def view_students():
    cursor.execute("SELECT * FROM students")
    rows = cursor.fetchall()

    print("\nStudent Records\n")
    for row in rows:
        print(row)

# search student
def search_student():
    id = input("Enter student ID to search: ")
    cursor.execute("SELECT * FROM students WHERE id=?", (id,))
    result = cursor.fetchone()
    print(result)

# delete student
def delete_student():
    id = input("Enter student ID to delete: ")

    cursor.execute(
        "DELETE FROM students WHERE id=?",
        (id,)
    )

    conn.commit()
    print("Student deleted successfully!")

# menu
while True:

    print("\nStudent Management System")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Delete Student")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_student()

    elif choice == "2":
        view_students()

    elif choice == "3":
        search_student()

    elif choice == "4":
        delete_student()

    elif choice == "5":
        break

    else:
        print("Invalid choice")

conn.close()