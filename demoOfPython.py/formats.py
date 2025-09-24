########        old style formating

name = 'farooq'
age = 23
print('OLD my name is', name, 'and my age is', age)

#######         modulo operator output formating

print('MODULO name is %s and my age is %d'%(name, age))
# print('name is %s and my age is %d'%(age, name))

#########       DOT Formating

x = 'DOT my name is {} and my age is {}'.format('farooq', 24)
y = 'my name is {} and my age is {}'.format(24, 'farooq')
print(x)
print(y)

#######         f' FORMATING
percentage = 94.8657
print(f'f-FORMAT ----hello my name is {name} and my age is {age}')
print(f'f-FORMAT ----hello my name is {name} and my age is {age}, my btech percentage {percentage:.2f}')

########################### for reading zeros
# num = 01
# print(num)            ###this gives error

num = 1
num2 = 102
print(f'{num:0{5}d}')
print(f'{num2:0{7}d}')


#################################### eval() FUNCTION
res = eval('52+3')
print(res)
print('53+3')
print(eval('53+3'))

# for input values at a time takeing integers and strings
inptNum = eval(input())
print(type(inptNum))
print('evalutaing list of input',inptNum) 
