import json
studentdata = {
    "id":1,
    "name":"kunal",
    "address":"gurgaon",
    "cont":89754773
}
print(json.dumps(studentdata,indent=4))
#here indent is just for the space between two key and anothers value
#if we will do 0 to the indent the dictionary will be in one line