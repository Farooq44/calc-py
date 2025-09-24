                #################   ARITHMETIC OPERATORS    ###################
num1 = 13
num2 = 25

print('addition', num1+num2)
print('multiplication', num1*num2)
print('division', num1/num2)
print('subtraction', num1-num2)
print('exponentiation', num1**num2)
print('floor division', num1//num2)
print('modulus', num1%num2)

#                #################   ASSIGNMENT OPERATORS    ###################
#FIRST EXAMPLE
a = 10  #O/P 10
print(a)

a+=5    # a =a+5
print(a)        #output=> a=15

a-=5    # a =a-5
print(a)        #output=> a=10

a*=5    # a =a*5
print(a)        #output=> a=50

a/=5    # a =a/5
print(a)        #output=> a=10.0

a%=5    # a =a%5
print(a)        #output=> a=0.0

a//=5   # a =a//5
print(a)        #output=> a=0.0

a**=5   # a =a**5
print(a)        #output=> a=0.0

# SECOND EXAMPLE

#                #################   COMPARISON OPERATORS    ###################

x = 10
y = 20
print(x==y)    #False
print(x!=y)    #True
print(x>y)     #False
print(x<y)     #True
print(x>=y)    #False
print(x<=y)    #True
#                #################   LOGICAL OPERATORS    ###################
a = True
b = False
print(a and b)   #False
print(a or b)    #True
print(not a)     #False
print(not b)     #True
#                #################   IDENTITY OPERATORS    ###################
x1 = 5
y1 = 5
print(x1 is y1)        #True
print(x1 is not y1)    #False
y1 = 10
print(x1 is y1)        #False
print(x1 is not y1)    #True
#                #################   MEMBERSHIP OPERATORS    ###################
list1 = [1, 2, 3, 4, 5]
print(3 in list1)        #True
print(6 in list1)        #False
print(3 not in list1)    #False
print(6 not in list1)    #True
#                #################   BITWISE OPERATORS    ###################
a = 10  # Binary: 1010
b = 4   # Binary: 0100
print(a & b)  # AND: 0000 -> 0
print(a | b)  # OR:  1110 -> 14
print(a ^ b)  # XOR: 1110 -> 14
print(~a)     # NOT: -1011 -> -11
print(a << 1) # Left Shift: 10100 -> 20
print(a >> 1) # Right Shift: 0101 -> 5

#                #################   TERNARY OPERATORS    ###################
age = 18
status = "Adult" if age >= 18 else "Minor"
print(status)  # Output: Adult

#                #################   SPECIAL OPERATORS    ###################
# Python does not have a specific "special operator" category, but we can consider the following
# Example of the walrus operator (:=) introduced in Python 3.8
if (n := 10) > 5:
    print(f"n is {n} and greater than 5")  # Output: n is 10 and greater than 5
# Example of the unpacking operator (*)
numbers = [1, 2, 3]
print(*numbers)  # Output: 1 2 3 
# Example of the unpacking operator (**) for dictionaries
data = {'a': 1, 'b': 2}
# print(**data)  # Output: a=1 b=2
