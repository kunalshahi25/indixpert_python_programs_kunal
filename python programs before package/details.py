import json
listdata=[]
dictdata = {
    "id" : 101,
    "name" : input("Enter name: "),
    "address": input("Enter address: "),
}
qualificationdict={}
qualificationlist=[]

qualificationdict["name"]= input("Enter Your Qualification Name: ")
qualificationdict["passingyear"]= input("Enter Your Qualification Passing Year: ")
qualificationlist.append(qualificationdict)

qualificationdict={}
qualificationdict["name"]= input("Enter Your Qualification Name: ")
qualificationdict["passingyear"]= input("Enter Your Qualification Passing Year: ")
qualificationlist.append(qualificationdict)

dictdata["qualification"]=qualificationlist

listdata.append(dictdata)
print(json.dumps(listdata,indent=4))