import sqlite3
con = sqlite3.connect("grading.db")
cur = con.cursor()


def add_student():
    name = input("Enter student name : ")
    dept = input("Enter department : ")
    sem = int(input("Enter semester : "))
    cur.execute(
        "INSERT INTO students(name, department, semester) VALUES(?,?,?)",
        (name, dept, sem)
    )
    con.commit()
    print("Student added successfully")


def view_students():
    cur.execute("SELECT * FROM students")
    data = cur.fetchall()
    print("\nStudent Details\n")
    for i in data:
        print(i)


def update_student():
    sid = int(input("Enter student id : "))
    new_name = input("Enter new name : ")
    cur.execute(
        "UPDATE students SET name=? WHERE id=?",
        (new_name, sid)
    )
    con.commit()
    print("Student updated")


def delete_student():
    sid = int(input("Enter student id : "))
    cur.execute(
        "DELETE FROM students WHERE id=?",
        (sid,)
    )
    con.commit()
    print("Student deleted")


def calculate_grade(mark):
    if mark >= 90:
        return "A"
    elif mark >= 75:
        return "B"
    elif mark >= 50:
        return "C"
    else:
        return "F"


def add_marks():
    sid = int(input("Enter student id : "))
    sub = input("Enter subject : ")
    mark = int(input("Enter marks : "))
    grade = calculate_grade(mark)
    cur.execute(
        "INSERT INTO marks(student_id, subject, marks, grade) VALUES(?,?,?,?)",
        (sid, sub, mark, grade)
    )
    con.commit()
    print("Marks added")


def view_marks():

    cur.execute("""
    SELECT students.name,
           marks.subject,
           marks.marks,
           marks.grade
    FROM students
    JOIN marks
    ON students.id = marks.student_id
    """)
    data = cur.fetchall()
    print("\nStudent Marks\n")
    for i in data:
        print(i)