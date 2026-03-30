#dictionaries create key-value pairs that associate a name(key) with a value
#python treates dictionaries like maps or objects
#objects are containers that have properties(characteristics) that describe an item or object
#objects have properties that when assigned a value describe part of an object

#Person - name, age
#Car - make,model,year

#dictionaries are flexible because we can describe them as objects or like an actual dictionary with terms and descriptions
#an object and a dictionary use the same syntax and are virtually the same thing...it differs from how we organize it

#First we can use it like a dictionary by have a list of related values that we want to associate with names (like terms and definitions in a dictionary)
#for instace lets say we are a bank, and we have a list of customers and their bank balances

#sytax for dict is dictname = {"keyname" : value}
bank_customers = {
    #keys are alwasy surrounded in quotes
    "Alice" : 100.00,
    "Tim" : 500.00,
    "Sam" : 3000.00
}

#we can display things in a dictions by their keys like this
for key in bank_customers:
    print(key, bank_customers[key])

#we can alos use a dict like an object in that we can describe characteristics about one item
#oftem times we organize it this way so we can use the keys as fields with values
#this is an example of an object
person_zach = {
    "name" : "Zach Hamby",
    "age" : 40,
    "city" : "Indy"
}

for detail in person_zach:
    print(detail,":",person_zach[detail])

#dicts are mutable - they can be modified and added to
#all you have to do is add a new key name with a value
#key names do have to be unique
#name_of_dictionary[newkeyname] = value
bank_customers["Zach"] = 50.00
#you can also debug dicts with the print()
print(bank_customers)

#if we want to modify the dict, we do the same thing, but we just have to know the name of the key
#what is actually happening when we make a new entry in a dict, is that it first searches to see if they key is already there or being used
#if it, it will just replace the value with the new value you have given it, otherwise it makes a new entry
bank_customers["Alice"] = 1000.00
print(bank_customers)

#we can search or get a single value using the get() function
alice_balance = bank_customers.get("Alice")
print(alice_balance)

#to delete we use the del keyword followed by the dict name and key
del bank_customers["Alice"]
print(bank_customers)

#seaching is similar to a list.. we can use the in keyword
key = "Tim"
if key in bank_customers:
    print(key, "is in the dict")
else:
    print(key, "is not in the dict")

#maybe want a more detailed search..ie keyname and value match search terms
find_name = "Tim"
value = 500.25

#.items() function with in keyword statements allows us to search things with keys AND values
for name, balance in bank_customers.items():
    if name == find_name and balance == value:
        print("Found Tim and his balance match")