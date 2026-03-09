import json

file="students.json"
def view_student():
    with open(file,"r")as file:
        students= json.load(file)

    if len(students) ==0:
        print("no record found")
        return
    for s in students:
        print(s)