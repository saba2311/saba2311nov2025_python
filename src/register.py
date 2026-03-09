import json
import uuid 

file_name = "students.json"
def register_student():
    with open(file,"r") as file:
        students= json.load(file)

    name = input("please enter name:")
    if name == "":
        print("name cannot be empty")
        return 
    
    if not name.isalpha():
        print("name must contain only letters")
        return
    email = input("please enter email:")

    if email == "":
        print("email cannot be empty")
        return

    if "@" not in email:
        print("email must contain @ symbol")
        return
    
    if ".com" not in email:
        print("email must end with .com")
        return
    
    address = input("please enter address:")

    if len(address)<5:
        print("address too short" )
        return
    
    student = {
        "id":str(uuid.uuid4())[:6],
        "name":name,
        "email":email,
        "address":address
    }
    students.append(student)
    
    with open(file,"w")as file:
        json.dump(students,file,indent=4)

    print("student registered successfully")
    

     