import json
list_student_data=[]

def menu():
    print("\n")
    print("1. Student Registration")
    print("2. View Student Record")
    print("3. Search Student Record")
    print("4. Delete Student Record")
    print("5. Exit")
    print("\n")
    option=int(input("Please Select any Option: "))
    return option

def student_registration():
    dictstudent={}
    dictstudent["id"]= int(input("Please Enter Student Id: "))
    dictstudent["name"]= input("Please Enter Student Name: ")
    dictstudent["address"]= input("Please Enter Student Address: ")
    list_student_data.append(dictstudent)
    return list_student_data

def student_record():
    if list_student_data == []:
        print("No record available")
    else:
        print(json.dumps(list_student_data,indent=4))

def student_search():
    if list_student_data == []:
        print("No record available")
    else:
        view_input=input("Enter The student id: ")
        for student in list_student_data:
            if student["id"] == int(view_input):
                print(json.dumps(student,indent=4))
            else:
                print("Id not found")    

def student_deletion():
    if list_student_data == []:
        print("No record available")
    else:    
        delete_id = int(input("Enter The Student Id to Delete: "))
        for student in list_student_data:
            if student["id"] == delete_id:
                list_student_data.remove(student)
                print("Student Deleted Successfully!")

while(True):
    output = menu()
    if output == 1:
        student_registration()
    elif output==2:
        student_record()
    elif output == 3:
        student_search()
    elif output==4:
        student_deletion()
    elif output==5:
        exit()
    else:
        print("Enter correct option")         