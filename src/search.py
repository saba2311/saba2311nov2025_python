import json
file = "students.json"

def search_student():
    with open(file,"r")as file:
        students = json.load(file)
    sid = input("please enter student id:")

    for s in students:
        if s["id"] == sid:
            print(s)
            return
    print("student not found")