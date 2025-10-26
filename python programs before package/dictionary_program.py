studentdata = {
    "id":1,
    "name":"kunal",
    "address":"gurgaon",
    "address1":"gurugram",
    "cont":89754773
}
# adding a new key without writing inside the dictionnry
studentdata["email"]="kunalshahi@gmail.com"
# if a key named email exist then it will overwrite if not then it will create a new key

# deleting a  key without deleting inside the dictionnry
del studentdata["address1"]

print(studentdata)
#to print value using key
print(studentdata["address"])
print(studentdata["cont"])

# printing using get it means get data from dictionary
print(studentdata.get("cont"))
