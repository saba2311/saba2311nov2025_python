import json 

file = "students.json"
def update_students():
    with open(file,"r")as file:
        students = json.load(file)

    sid = input("please enter student id:")

    for s in students:
        if s["id"] == sid:
            s["name"] == input("new name:")
            s["email"] == input("new email:")
            s["address"] == input("new address:")
            with open(file,"w")as file:
                json.dump(students,file,indent=4)

            print("student update")
            return
        print("student not found")

        