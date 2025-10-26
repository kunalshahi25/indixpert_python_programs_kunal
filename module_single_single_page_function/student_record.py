from student_registration import list_student_data
def student_record():
    if list_student_data == []:
        print("No record available")
    else:
        print(list_student_data)