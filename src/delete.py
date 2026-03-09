import json
file = "students.json"

def delete_student():
    with open(file,"r")as file:
        students = json.load()
    sid = input("please enter student id:")
    new_list = []
    for s in students:
        if s["id"] != sid:
            new_list.append(s)

    with open(file,"w")as file:
        json.dump(new_list,file,indent=4)

    print('student deleted')