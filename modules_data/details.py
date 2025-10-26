list_student_data=[]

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
        print(list_student_data)
        
def student_search():
    if list_student_data == []:
        print("No record available")
    else:
        view_input=input("Enter The student id: ")
        for student in list_student_data:
            if student["id"] == int(view_input):
                print(student)
            else:
                print("Id not found")

