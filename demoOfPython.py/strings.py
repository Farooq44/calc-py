            ###########################STRINGS###########################
# Strings are arrays of characters, used to store text data.
# Strings in Python are surrounded by either single quotation marks, or double quotation marks. 
# 'hello' is the same as "hello".
# You can display a string literal with the print() function:
print("Hello")
# Multiline strings can be denoted using triple quotes, ''' or """.
a = '''Lorem ipsum dolor sit amet,
consectetur adipiscing elit,
sed do eiusmod tempor incididunt
ut labore et dolore magna aliqua.'''
print(a)
# Strings are arrays, like arrays in many other programming languages.
# However, Python does not have a character data type, a single character is simply a string
# with a length of 1.
# Square brackets can be used to access elements of the string.
a = "Hello, World!"
print(a[1])  # e
print(len(a))  # 13

# checking the presence of a substring in a string
txt = "The best things in life are free!"
print("things" in txt)  # True
print("expensive" in txt)  # False
print("expensive" not in txt)  # True
print("life" not in txt)  # False
########################################################
# Slicing
b = "Hello, World!"
print(b[3:6])  # llo
#slice from start to position 5 (not included)
print(b[:5])  # Hello
#slice from position 2 to the end
print(b[2:]) # llo, World!
#Negative indexing means start from the end
#-1 refers to the last item, -2 refers to the second last item etc.
print(b[3:7])  # Worl
print(b[-1:-5:-1]) #!dlr
#Modify Strings
#Strings are immutable, meaning they cannot be changed.
#But we can create a new string based on the old one.
a = "Hello, World!"
print(a.upper())  # HELLO, WORLD!
print(a.lower())  # hello, world!
print(a.replace("l", "J"))  # Jello, World!
print(a.split(","))  # ['Hello', ' World!']
print(a.swapcase())  # ['Hello', ' World!']
c= " Hello, World! "
print(c.strip())  # "Hello, World!" (removes whitespace from the beginning or the end)
print(a.split(" "))  # ['Hello,', 'World!'] (split the string into a list)
#String Concatenation
a = "Hello"
b = "world"
c = a+ " " + b
print(c)  # Hello world
#code repetation
# if we need to repeate any code by number of times we use "CODE REPETATION(*)"
s1='mr.coder '
print(s1*100) # mr.coder  prints contineously for 100times
#String Formatting
age = 36
txt = "My name is John, and I am {age}"
print(txt)  # My name is John, and I am {age}
txt = "My name is John, and I am {}"
print(txt.format(age))  # My name is John, and I am 36
#Escape Characters
#To insert characters that are illegal in a string, use an escape character.
#An escape character is a backslash \ followed by the character you want to insert.
txt = "We are the so-called \"Vikings\" from the north."
print(txt)  # We are the so-called "Vikings" from the north.
#Other escape characters include:
#\' 	Single Quote
#\\ 	Backslash
#\n 	New Line
#\r 	Carriage Return
#\t 	Tab
#\b 	Backspace
#\f 	Form Feed
#\ooo 	Octal value
#\xhh 	Hex value
x1="*"
print(x1)
print(x1*2)
print(x1*3)
print(x1*4)
print(x1*5)

sbcd = "im a cool man. i can be mad"

print(sbcd.swapcase())
print(sbcd.capitalize())
print(sbcd.capitalize())
print(sbcd.find('mad'))
print(sbcd.index('a'))
print(sbcd.count('mad'))

