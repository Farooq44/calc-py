# a=10
# b=26

# a, b = b, a
# print(a,b)

# temp = a
# a = b
# b = temp
# print(a,b)

# num1 = 110
# num2 = 20

# var1 = 'this is my different code'
# print(var1.center(100, '@'))
# print(var1.count('e'))
# print(var1.endswith('code'))

# val1 = 'madam'
# val2 = 'madam' 
# print(val1.find('d')) #2
# print(val1.index('m')) #1
# # format()              ##########################################################################################
# name = "Farooq"
# age = 23
# studentId = '244ECM71399'
# print("my name is {} and my age is {}".format(name, age))
# stdDetails = f"student name is {name}, age is {age} and student id is {studentId}"
# print(stdDetails)

# ########### join() ##########################################################################################
# myDict = {'name' : 'Farooq', 'age': 23,}
# mySperator = "TEST"
# print(mySperator.join(myDict)) #nameTESTage
# print(mySperator.join(myDict.values())) #FarooqTEST23
# print(mySperator.join(myDict.keys())) #nameTESTage

#######################practice##########################
# nmt = tuple(map(str, input().split()))
# print(nmt.count('banana'))
# print(nmt.index('banana'))
# print(nmt)

# t = tuple(map(str, input().split()))
# x = t.count('banana')
# print(x)

# tu = tuple(map(int, input().split()))

#if 5 in tu:
 #   print(True)
#else:
 #   print(False)
    
abc = (1, 2, 3, 4, 6)
print(len(abc))

dic1 = {'name': 'Farooq', 'age': 23, 'studentId': '244ECM71399'}
print(list(dic1.keys()))
print(dict(dic1.items()))

emptySet = {}
print(type(emptySet))

# intSet = set(map(int, input().split()))
# print(type(intSet))
# print(intSet)
#################################### SET OPERATIONS ####################################
s1 = {1, 2, "Hi", "Hello"}
s2 = {'python', 'JAVA'}
print("union:", s1.union(s2))
print("intersection:",  s1.intersection(s2))
print("difference", s1.difference(s2))
print("symmetric difference:", s1.symmetric_difference(s2))
print("issubset:",  s1.issubset(s2))
print("issuperset:", s1.issuperset(s2))
print("isdisjoint:", s1.issuperset(s2))
##
s1.add(100) # value is added to the variable "s1"
s1.add(1) # value is not added because "1" is alreaddy present in the set, "set don't allow duplicates".
print(s1)
s1.pop("hi")
print(s1)

#####################################################LIST to DICTIONARY #############################
lst = [['a',1], ['b',2], ['c',3]]           ###Nested List
print(dict(lst))

#Tuple to list,string,set conversions

t = tuple(map(int, input().split()))
print(t)
print('string conv:', str(t))
print('list conv:', list(t))
print('set conv', set(t))

# sets to string, tuple, list
sets = set(map(int, input().split()))
print(sets)
print('string conv:', str(sets))
print('list conv:', list(sets))
print('set conv', set(sets))