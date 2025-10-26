import json
listdata=[]
dictdata = {
    "id" : 101,
    "name" : "Kunal Shahi",
    "address": "Gurgaon"
}
qualificationdict={}
qualificationlist=[]

qualificationdict["name"]= "10th"
qualificationdict["passingyear"]= "2022"
qualificationlist.append(qualificationdict)

qualificationdict={}
qualificationdict["name"]= "12th"
qualificationdict["passingyear"]= "2024"
qualificationlist.append(qualificationdict)

dictdata["qualification"]=qualificationlist

listdata.append(dictdata)
print(json.dumps(listdata,indent=4))
print(listdata[0]["qualification"][0]["name"])
