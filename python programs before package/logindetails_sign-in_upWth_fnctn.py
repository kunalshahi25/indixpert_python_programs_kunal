stored_id_pass = {"user_id_initial":"kunal@123","password": "kunal123"}
print("1. Login\n2. SignUp\n3. Exit")
option= int(input("Please enter any option: "))
flag = 0
fllaag = 0

def fnctn_view_edit():
    print("1. For view profile: ")                    
    print("2. For edit profile: ")                    
    print("3. For Exit: ")

student_detail_dict= {}

if option ==1:
    
    user_id = input("Please enter email id: ")
    user_passs = input("Please enter password: ")
    if user_id == stored_id_pass["user_id_initial"] and user_passs == stored_id_pass["password"] :
        print("Login Successfully")
        flag +=1
    else:
        print("Invalid UserId and Password")
        for i in range (3):
            print(f"You have {3-i} attempts.")
            user_id = input("Please enter email id: ")
            user_passs = input("Please enter password: ")
            if user_id == stored_id_pass["user_id_initial"] and user_passs == stored_id_pass["password"] :
                print("Login Successfully")
                flag +=1
                break
            else:
                print("Invalid UserId and Password") 
            
                       
elif option == 2:
    student_detail_dict["std_id"] = input("Please enter student id: ")
    student_detail_dict["std_name"] = input("Please enter student name: ")
    student_detail_dict["std_email"] = input("Please enter student email: ")
    student_detail_dict["std_address"] = input("Please enter student address: ")
    student_detail_dict["std_cont"] = int(input("Please enter student contact details: "))
    student_detail_dict["std_password"] = input("Please enter student password: ")
    fllaag += 1
    print("Please login now")
    user_name = input("Please enter email id: ")
    user_passswrd = input("Please enter password: ")
    if user_name == student_detail_dict["std_email"] and user_passswrd == student_detail_dict["std_password"] :
        print("Login Successfully")
        flag += 1
    else:
        print("Invalid UserId and Password")
        for i in range (3):
            print(f"You have {3-i} attempts.")
            user_name = input("Please enter email id: ")
            user_passswrd = input("Please enter password: ")
            if user_name == student_detail_dict["std_email"] and user_passswrd == student_detail_dict["std_password"] :
                print("Login Successfully")
                flag += 1
                break
            else:
                print("Invalid UserId and Password")
                
                
elif option ==3:
    exit()
else:
    print("Enter correct option")
if flag>0:
    fnctn_view_edit()
    select_opt = int(input("Please select any option: "))
    if select_opt == 1:
        if student_detail_dict == {}:
            print("Please sign up first!\n")
            
            student_detail_dict["std_id"] = input("Please enter student id: ")
            student_detail_dict["std_name"] = input("Please enter student name: ")
            student_detail_dict["std_email"] = input("Please enter student email: ")
            student_detail_dict["std_address"] = input("Please enter student address: ")
            student_detail_dict["std_cont"] = int(input("Please enter student contact details: "))
            student_detail_dict["std_password"] = input("Please enter student password: ")
            fllaag += 1
            print("You have Successfully Registered.")

            print("Please login now")
            user_name = input("Please enter email id: ")
            user_passswrd = input("Please enter password: ")
            if user_name == student_detail_dict["std_email"] and user_passswrd == student_detail_dict["std_password"] :
                print("Login Successfully")
                flag += 1
                fnctn_view_edit()
                select_opt = int(input("Please select any option: "))
                if select_opt == 1:
                    yes_no= input("Do you want to show your password also? \"Yes\" or \"No\" : ")
                    if yes_no=="Yes":
                        print(student_detail_dict)
                    elif yes_no == "No":
                        del student_detail_dict["std_password"]
                        print(student_detail_dict) 
                    else:
                        print("Write only \"Yes\" or \"No\".")    
                        for i in range(3):
                            fnctn_view_edit()
                            select_opt = int(input("Please select any option: "))
                            if select_opt == 1:
                                yes_no= input("Do you want to show your password also? \"Yes\" or \"No\" : ")
                                if yes_no=="Yes":
                                    print(student_detail_dict)
                                    break
                                elif yes_no == "No":
                                    del student_detail_dict["std_password"]
                                    print(student_detail_dict)
                                    break 
                                else:
                                    print("Write only \"Yes\" or \"No\".")
                #at this point edit option to be added and exit one
            else:
                print("Invalid UserId and Password")
                for i in range (3):
                    print(f"You have {3-i} attempts.")
                    user_name = input("Please enter email id: ")
                    user_passswrd = input("Please enter password: ")
                    if user_name == student_detail_dict["std_email"] and user_passswrd == student_detail_dict["std_password"] :
                        print("Login Successfully")
                        flag += 1
                        fnctn_view_edit()
                        select_opt = int(input("Please select any option: "))
                        if select_opt == 1:
                            yes_no= input("Do you want to show your password also? \"Yes\" or \"No\" : ")
                            if yes_no=="Yes":
                                print(student_detail_dict)
                            elif yes_no == "No":
                                del student_detail_dict["std_password"]
                                print(student_detail_dict) 
                            else:
                                print("Write only \"Yes\" or \"No\".")    
                                for i in range(3):
                                    fnctn_view_edit()
                                    select_opt = int(input("Please select any option: "))
                                    if select_opt == 1:
                                        yes_no= input("Do you want to show your password also? \"Yes\" or \"No\" : ")
                                        if yes_no=="Yes":
                                            print(student_detail_dict)
                                            break
                                        elif yes_no == "No":
                                            del student_detail_dict["std_password"]
                                            print(student_detail_dict)
                                            break 
                                        else:
                                            print("Write only \"Yes\" or \"No\".")
                        break
                    else:
                        print("Invalid UserId and Password")
        else:
            yes_no= input("Do you want to show your password also? \"Yes\" or \"No\" : ")
            if yes_no=="Yes":
                print(student_detail_dict)
            elif yes_no == "No":
                del student_detail_dict["std_password"]
                print(student_detail_dict)  
            else:
                print("Write only \"Yes\" or \"No\".")
                for i in range(2):
                    yes_no= input("Do you want to show your password also? \"Yes\" or \"No\" : ")
                    if yes_no=="Yes":
                        print(student_detail_dict)
                    elif yes_no == "No":
                        del student_detail_dict["std_password"]
                        print(student_detail_dict)  
                    else:
                        print("Write only \"Yes\" or \"No\".")
    elif select_opt==2:
        if student_detail_dict == {}:
            print("Please Sign up first!")               
    #at this point edit option to be added and exit one             