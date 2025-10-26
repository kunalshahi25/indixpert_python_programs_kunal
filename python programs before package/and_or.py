# number= int(input("Enter any number: "))
# if  number >0 and number<10:
#     print(f"The number is +ve ")



# listdata = [1,2,3,4,5]
# backup = listdata.copy()
# listdata.clear()
# print(listdata)
# print(backup)

import json
dictdata={"id": 101, "name": "kunal", "address":"ggn"}
print(json.dump(dictdata,indent=2))

# import datetime
# print(datetime.datetime.now())