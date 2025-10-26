import json
list_data = []

for i in range(2):
    dict_data = {}
    dict_data["id"] = int(input("Enter The Id: "))
    dict_data["name"] = input("Enter Your Name: ")
    dict_data["address"] = input("Enter Your Address: ")
    list_data.append(dict_data)

print(json.dumps(list_data,indent= 4))

print("Search By:\n1: Id\n2: Name\n3: Address")
option = input("Select Any Option: ")

index_no = input("Enter The place Where You Want to Search: ")

if option == "id":
    if index_no == 1:
        print(list_data[index_no - 1]["id"])
    elif index_no == 2:
        print(list_data[index_no - 1]["id"])
    else:
        print("Enter Correct Index Number")

elif option == "name":
    if index_no == 1:
        print(list_data[index_no - 1]["name"])
    elif index_no == 2:
        print(list_data[index_no - 1]["name"])
    else:
        print("Enter Correct Index Number")

elif option == "address":
    if index_no == 1:
        print(list_data[index_no - 1]["address"])
    elif index_no == 2:
        print(list_data[index_no - 1]["address"])
    else:
        print("Enter Correct Index Number")

else:
    print("Enter Correct Option.")