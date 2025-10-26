from details import student_registration as sr
from details import student_record as str
from details import student_search as ss

import details

def menu():
    print("\n")
    print("1. Student Registration")
    print("2. View Student Record")
    print("3. Search Student Record")
    print("4. Exit")
    print("\n")
    option=int(input("Please Select any Option: "))
    return option

while(True):
    output = menu()
    if output == 1:
        sr.student_registration()
    elif output==2:
        str.student_record()
    elif output == 3:
        ss.student_search()
    elif output==4:
        exit()
    else:
        print("Enter correct option")         