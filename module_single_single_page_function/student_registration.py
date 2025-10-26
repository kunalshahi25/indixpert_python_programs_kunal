list_student_data=[]

def student_registration():
    dictstudent={}
    dictstudent["id"]= int(input("Please Enter Student Id: "))
    dictstudent["name"]= input("Please Enter Student Name: ")
    dictstudent["address"]= input("Please Enter Student Address: ")
    list_student_data.append(dictstudent)
    return list_student_data