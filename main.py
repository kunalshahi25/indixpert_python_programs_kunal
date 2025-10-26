from MyPackageCalculator import calculator_divide
from MyPackageCalculator import calculator_into
from MyPackageCalculator import calculator_sub
from MyPackageCalculator import calculator_sum

def menu():
    print("1. Sum")
    print("2. Subtract")
    print("3. Multiply")
    print("4. Divide")
    print("5. Exit")
    
    option= int(input("Enter any option: "))
    return option

while(True):
    output = menu()
    if output == 5:
        exit()
    
    print("Enter two numbers: ")
    num1 = int(input("Enter 1st number: "))
    num2 = int(input("Enter 2nd number: "))
    
    if output==1:
        print(f"This is the output:{calculator_sum.add_numbers(num1,num2)}")
    elif output==2:
        print(f"This is the output:{calculator_sub.subtract_numbers(num1,num2)}")
    elif output==3:
        print(f"This is the output:{calculator_into.multiply_numbers(num1,num2)}")
    elif output==4:
        print(f"This is the output:{calculator_divide.divide_numbers(num1,num2)}")
    else:
        print("Enter correct option.")  