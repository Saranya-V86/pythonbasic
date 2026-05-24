d1={"F_name":"Saranya",
    "L_name":"Vageesh",
    "Age":40,
    "City":"Bangalore"
    }
# print(d1)
# d1["Age"]=37
# print(d1)
# d1["Marks"]=80
# print(d1)

# Exercise 1: Perform basic dictionary operations
# Perform following operations on given dictionary
# Add New Key-Value Pair: Add a new key-value pair, 'profession': 'Doctor', to the dictionary and print the updated dictionary.
# Modify Value: Change the value of the age key to 40 in the dictionary and print the updated dictionary.
# Access Key: Print the value associated with the city key.
d1["Profession"]="Tester"
print(d1)

d1["Age"]=40
print(d1)

print(d1["City"])


# Exercise 2: Perform dictionary operations
# Perform following operations on given dictionary
# Remove Key-Value Pair : Remove the profession key-value pair from the dictionary.
# Get Items (Key-Value Pairs): Print all key-value pairs (items) in the dictionary.
# Check if Key Exists in the dictionary

del d1["City"]

print(d1["F_name"],d1["L_name"])

if "Age" in d1:
    print("Key exists!")
else:
    print("Key doesnt exist")

# Exercise 3: Dictionary from Lists
keys = ["F_name", "L_name", "Age", "City"]
values = ["Saranya", "Vageesh", 40, "Bangalore"]

d1={keys:values for keys,values in zip(keys,values)}
print(d1)

# Exercise 4: Clear Dictionary
d1.clear()
print(d1)

# Exercise 5: Merge two Python dictionaries into one
dict1 = {"F_name": "Saranya", "L_name": "Vageesh"}
dict2 = {"Age": 40, "City": "Bangalore"}

dic_var= {**dict1,**dict2}
print(dic_var)

# Exercise 6: Count Character Frequencies

var="saranya"
d1={}
for i in var:
    if i in d1:
        d1[i]+=1
    else:
        d1[i]=1
print(d1)        

# Exercise 7: Access Nested Dictionary
sampleDict = {
    "class": {
        "student": {
            "name": "Mike",
            "marks": {
                "physics": 70,
                "history": 80
            }
        }
    }
}
print(sampleDict["class"]["student"]["name"])

# Exercise 8: Print the value of key ‘history’ from nested dict
print(sampleDict["class"]["student"]["marks"]["history"])


# Exercise 9: Modify Nested Dictionary
sampleDict["class"]["student"]["marks"]["physics"]=100
print(sampleDict)


# Exercise 10: Initialize dictionary with default values
# Given:
employees = ['Kelly', 'Emma']
defaults = {"designation": 'Developer', "salary": 8000}
var=dict.fromkeys(employees,defaults) #assigning a dic a particular / each and every values from list
print(var)
