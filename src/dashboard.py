from.register import register_student
from.search import search_student
from.update import update_students
from.delete import delete_student
from.view import view_student

def start():
    while True:
        print("1.register")
        print("2.search")
        print("3.update")
        print("4.delete")
        print("5.view")
        print("6.exit")

        choice = input("please enter choice:")

        if choice =="1":
            register_student()
        elif choice == "2":
            search_student()
        elif choice == "3":
            update_students()
        elif choice == "4":
            delete_student()
        elif choice == "5":
            view_student()
        elif choice == "6":
            print("program closed")
            break
        else:
            print("invalid choice")

    