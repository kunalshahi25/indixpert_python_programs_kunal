listdata= []
studentdata1 = {
    "id": int(input("Enter Your id: ")),
    "name": input("Enter Your Name: "),
    "address": input("Enter Your Address: "),
    "contact": int(input("Enter Your Contact number: ")),
    "qualification1": input("Enter Your 1st qualification: "),
    "passing_year1": input("Enter Passing Year: "),
    "qualification2": input("Enter Your 2nd qualification: "),
    "passing_year2": input("Enter Passing Year: "),
    
}
studentdata2 = {
    "id": int(input("\nEnter Your id: ")),
    "name": input("Enter Your Name: "),
    "address": input("Enter Your Address: "),
    "contact": int(input("Enter Your Contact number: ")),
    "qualification1": input("Enter Your 1st qualification: "),
    "passing_year1": input("Enter Passing Year: "),
    "qualification2": input("Enter Your 2nd qualification: "),
    "passing_year2": input("Enter Passing Year: "),
    "qualification3": input("Enter Your 3rd qualification: "),
    "passing_year3": input("Enter Passing Year: "),
    "qualification4": input("Enter Your 4th qualification: "),
    "passing_year4": input("Enter Passing Year: "),
}
listdata.append(studentdata1)

listdata.append(studentdata2)
print(listdata)
print(listdata[0])