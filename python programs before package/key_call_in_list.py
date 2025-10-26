import json
listdata= []
studentdata1 = {
    "id": 1,
    "name": "kunal",
    "address": "gurgaon",
    "qualification":[{"name" : input("Enter The Qualification Name: "),
                      "passing_year":input("Enter Passing Year: ")},{"name2" : input("Enter The Qualification Name: "),
                      "passing_year2":input("Enter Passing Year: ")}]
}
studentdata2 = {
    "id": "2",
    "name": "kunal",
    "address": "ason",
}
listdata.append(studentdata1)
listdata.append(studentdata2)
print(json.dumps(listdata,indent=4))
# print(listdata[0]["name"])
# The upper line is for printing the dictionary key which is inside a list