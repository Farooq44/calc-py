# d = {}
# entInputs = dict(map(int, input().split()))
# print(entInputs)

# set1 = set(map(int, input().split())) # space is degault for spllit, so while entering input values need to space for each number/value
# set2 = set(map(int, input().split()))
# result = set1 | set2
# print("union values", set1.union(set2))
# print("intersection values", set1.intersection(set2))
# print("difference values", set1.difference(set2))
# print("symmetric difference values", set1.symmetric_difference(set2))
# print("issubset:", set1.issubset(set2))
# print("issuperset:", set1.issuperset(set2))
# print("isdisjoint:", set1.isdisjoint(set2))
# print(set1,set2)


# print("union values", set1 | set2)
# print("intersection values", set1 & set2)
# print("difference values", set1 - set2)
# print("symmetric difference values", set1 ^ set2)
# print("issubset:", set1 < set2)
# print("issuperset:", set1 > set2)
# print("isdisjoint:", set1.isdisjoint(set2))


###################################################### ARTHEMATIC CALCULATOR ######################################################
a = int(input())
c = input()
b = int(input())

if c == '+':
    print(a + b)
elif c == '-':
    print(a - b)
elif c == '*':
    print(a * b)
elif c == '/':
    print(a / b)
elif c == '^':
    print(a ^ b)    # bitwise XOR operator
elif c == '//':
    print(a // b)   # floor division gives integer value as output
elif c == '%':
    print(a % b)    # modulus gives remainder as output
elif c == '**':
    print(a ** b)   # exponentiation operator gives power value as output
else:
    print('enter correct operator')

#######################################################################################################################################
