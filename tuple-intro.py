#tuples are similar to lists, but they are immutable.  They cannot be changed after creation
#list of constants
#tuples are faster than lists
#values that should not be changed or modified
#great for fixed data or fixed choices
#they only way to "change" a tuple is to make a new one and import data from the old one

#first lets talk about immutability
#strings are technically immutable - you cannot replace individual letters in a string
#string in most languages are an immutable array of characters
#you can replace the whole thing, but not one individual letter

# name = "zach"
# name = "Tim"
# name[0] = "J"  #cannot do that

#tuples use () to store items... tuplename = (dataitems)
#accessing tuples is almost identical to accessing lists
states = ("IL", "KY", "IN")

for state in states:
    print(state)

looking_for = "IL"
found = looking_for in states
print(found)

#Maybe you need to create another tuple from two other tuples. Tuples can only be combined or accessed

states2 = ("FL","NY","TN")

states3 = states + states2
print(states3)