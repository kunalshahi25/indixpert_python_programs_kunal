from student_registration import list_student_data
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