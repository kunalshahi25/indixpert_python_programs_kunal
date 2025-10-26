email_vldation = "@"
email_vldation1 = ".com"
flag = 0
flag1 = 0
# print("Welcome ! Please Sign Up.")
# name = input("Enter Your Name: ")
def email_validation_function():
    email = input("Enter Your Email: ")     
    if email_vldation in email and email_vldation1 in email:
        flag1=0
    else:
        flag1+=1

def password_validation(password):
    if len(password) < 8:
        return False
    
    i_upper = False
    i_lower = False
    i_digit = False
    i_special = False
    
    for i in password:
            if i.isupper():
                i_upper = True
            elif i.islower():
                i_lower = True 
            elif i.isdigit():
                i_digit = True
            elif i.isalnum():
                i_special = True   
                
    return i_special and i_digit and i_lower and i_upper
           
    
user_name=input("Enter Username: ")
if user_name.isalpha():
    flag += 1
    
if flag == 0:
    print("Enter the user name only in alphabet")    
else:
    email_validation_function()   
    if flag1>0:
        print("Invalid Email")
    else:
        password = input("Enter Your Password: ")
        password_validation()
   
# cfrm_password = input("Confirm Your Password: ")

# print("Please Login Now !")
# user_name = print("Please Enter User Name: ")
# user_password = print("Please Enter Password: ")

