#to initialize a list we are going to set a variable name and have it equal multiple items

groceries = ["bananas", "apples", "oranges"]

# grab items out of a list
# for in loop that says- for each item in this list, display it
for item in groceries:
    print(item)

#append function adds to a list
groceries.append("bread")


#search for an item...you just ask if item_name(var_name) in list
looking_for = input("What grocery do you want to delete from the list? ")
found = looking_for in groceries
#if item is found...delete item from list
if found == True:
    print("Found the value")
    groceries.remove(looking_for)
    print("Removed")
else:
    print("Value not found!")

print(groceries)


#sort a list
groceries.sort(reverse=True)
print(groceries)

#length of a list len()
print(len(groceries))


test_scores = [95,90,80,65]
for test_score in test_scores:
    test_score = test_score + 5
    print(test_score)

print(test_scores)


test_scores_updated = []

for test_score in test_scores:
    test_score = test_score + 5
    test_scores_updated.append(test_score)

print(test_scores_updated)

#if you want to modify the original list with new values, you have to directly grab their indexes
#we can do that by finding the length of a list and using a for in range loop to grab them
#this is similar to how a traditional for loop would grab data in other languages
for i in range(len(test_scores)):
    test_scores[i] = test_scores[i] + 5

print(test_scores)