                        ###############################LISTS###############################
# A list is a collection which is ordered and changeable. In Python lists are written with square brackets.
thislist = ["apple", "banana", "cherry"]
print(thislist)  # ['apple', 'banana', 'cherry']
print(len(thislist))  # 3
print(type(thislist))  # <class 'list'>
# Access Items
# You access the list items by referring to the index number:
print(thislist[1])  # banana
# Negative Indexing
# Negative indexing means start from the end of the list. -1 refers to the last item, -2 refers to the second last item etc.
print(thislist[-1])  # cherry
# Range of Indexes
# You can specify a range of indexes by specifying where to start and where to end the range.
# When specifying a range, the return value will be a new list with the specified items.
print(thislist[1:3])  # ['banana', 'cherry']
print(thislist[:2])  # ['apple', 'banana']
print(thislist[2:])  # ['cherry']
# Change Item Value
# To change the value of a specific item, refer to the index number:
thislist[1] = "blackcurrant"
print(thislist)  # ['apple', 'blackcurrant', 'cherry']
# Loop Through a List
for x in thislist:
    print(x)
# Check if Item Exists
if "apple" in thislist:
    print("Yes, 'apple' is in the fruits list")
# List Length
print(len(thislist))  # 3
# Add Items
thislist.append("orange")
print(thislist)  # ['apple', 'blackcurrant', 'cherry', 'orange']
thislist.insert(1, "banana")
print(thislist)  # ['apple', 'banana', 'blackcurrant', 'cherry', 'orange']

list1 = ["a", "b", "c", 10, 20,30]
val = list1.index(20)
print(val)  # 4
list1.remove(20)
print(list1)  # ['a', 'b', 'c', 10, 30]
list1.pop(3) # removes the item at the specified index
print(list1)  # ['a', 'b', 'c', 30]
list1.pop() # removes the last item
print(list1)  # ['a', 'b', 'c']
list1.clear() # removes all the items
print(list1)  # []
thislist.extend(["mango", "grapes"])
print(thislist)  # ['apple', 'banana', 'blackcurrant', 'cherry', 'orange', 'mango', 'grapes']
# Remove Items
thislist.remove("banana")
print(thislist)  # ['apple', 'blackcurrant', 'cherry', 'orange', 'mango', 'grapes']
thislist.pop()  # removes the last item
print(thislist)  # ['apple', 'blackcurrant', 'cherry', 'orange', 'mango']
thislist.pop(1)  # removes the item at the specified index
abc = [1,2,3,4,5]
cde = abc.reverse()
print(cde)  # None


lst1 = [3, 1, 4, 2, 5]
num = 4
y = num in lst1
print(y)  # True

######################TUPLES###############################
# A tuple is a collection which is ordered and unchangeable, immutable, hetrogenious datatype. In Python tuples are written with round brackets.
#Ordered, unchangeable, allows duplicate values and index based and sliceable
thistuple = ("apple", 1, 2, 3.5, [10,20,30], "Codegnan")
print(thistuple) # ('apple', 1, 2, 3.5, [10, 20, 30], 'Codegnan')
print(len(thistuple))  # 6
#read tuple of integers from user
tpl = tuple(map(int, input("Enter integers separated by space: ").split()))
tpl = tuple(map(str, input("Enter integers separated by space: ").split()))

tuple1 = (input(), input(), input(), input(),)
t = tuple(map(int, input().split()))