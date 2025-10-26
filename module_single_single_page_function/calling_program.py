from menu import menu
from student_registration import student_registration
from student_record import student_record
from student_search import student_search

while(True):
    output = menu()
    if output == 1:
        student_registration()
    elif output==2:
        student_record()
    elif output == 3:
        student_search()
    elif output==4:
        exit()
    else:
        print("Enter correct option")