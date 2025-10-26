count = 0
negative = 0
num1 = int(input("Enter 1st number: "))
num2 = int(input("Enter 2nd number: "))
num3 = int(input("Enter 3rd number: "))
num4 = int(input("Enter 4th number: "))
num5 = int(input("Enter 5th number: "))

if num1 > 0:
    count = count + 1
else:
    negative +=1

if num2 > 0:
    count = count + 1
else:
    negative +=1

if num3 > 0:
    count = count + 1
else:
    negative +=1

if num4 > 0:
    count = count + 1
else:
    negative +=1

if num5 > 0:
    count = count + 1
else:
    negative +=1


    
print("This is number of positive numbers: ",count,"\n")    
print("This is number of negative numbers: ",negative)    