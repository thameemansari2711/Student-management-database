import mysql.connector

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Jithin@cr7vk18",
    database="student_management"
)

cursor = conn.cursor()

def add_student():
    name = input("Enter Name: ")
    age = int(input("Enter Age: "))
    course = input("Enter Course: ")
    email = input("Enter Email: ")

    sql = """
    INSERT INTO students(name, age, course, email)
    VALUES (%s, %s, %s, %s)
    """

    cursor.execute(sql, (name, age, course, email))
    conn.commit()

    print("Student Added Successfully!")

def view_students():
    cursor.execute("SELECT * FROM students")

    students = cursor.fetchall()

    print("\nID | Name | Age | Course | Email")
    print("-" * 60)

    for student in students:
        print(student)

def search_student():
    name = input("Enter Student Name: ")

    cursor.execute(
        "SELECT * FROM students WHERE name=%s",
        (name,)
    )

    result = cursor.fetchall()

    for row in result:
        print(row)

def update_student():
    student_id = int(input("Enter Student ID: "))
    new_course = input("Enter New Course: ")

    cursor.execute(
        "UPDATE students SET course=%s WHERE id=%s",
        (new_course, student_id)
    )

    conn.commit()

    print("Student Updated Successfully!")

def delete_student():
    student_id = int(input("Enter Student ID: "))

    cursor.execute(
        "DELETE FROM students WHERE id=%s",
        (student_id,)
    )

    conn.commit()

    print("Student Deleted Successfully!")

while True:

    print("\n===== STUDENT MANAGEMENT SYSTEM =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Exit")

    choice = input("Enter Choice: ")

    if choice == "1":
        add_student()

    elif choice == "2":
        view_students()

    elif choice == "3":
        search_student()

    elif choice == "4":
        update_student()

    elif choice == "5":
        delete_student()

    elif choice == "6":
        print("Thank You!")
        break

    else:
        print("Invalid Choice")

cursor.close()
conn.close()
