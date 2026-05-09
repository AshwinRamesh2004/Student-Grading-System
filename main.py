from operations import *

while True:
    print("\n===== STUDENT GRADING SYSTEM =====")
    print("1.Add Student")
    print("2.View Students")
    print("3.Update Student")
    print("4.Delete Student")
    print("5.Add Marks")
    print("6.View Marks")
    print("7.Exit")

    choice=input("Enter your choice : ")

    if choice=="1":
        add_student()

    elif choice=="2":
        view_students()

    elif choice=="3":
        update_student()

    elif choice=="4":
        delete_student()

    elif choice=="5":
        add_marks()

    elif choice=="6":
        view_marks()

    elif choice=="7":
        print("Thank You")
        break

    else:
        print("Invalid Choice")