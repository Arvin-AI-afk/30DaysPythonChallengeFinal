# Exercises - Day 1

# Exercises: Level 1 (CMD Prompt) & Exercises: Level 2 (VS Code)

# 2.1 Create a folder named 01_Day_Introduction inside 30DaysOfPython folder. Inside 01_Day_Introduction folder, create a python file helloworld.py and repeat questions 1, 2, 3 and 4. Remember to use print() when you are working on a python file. Navigate to the directory where you have saved your file, and run it.

# 1. Check the python version you are using
# python --version                     # Output is Python 3.11.9

# 2. Open the python interactive shell and do the following operations. The operands are 3 and 4
print('MATHEMATICAL OPERATIONS')

# i. Addition (+)
print('3 + 4 =', 3 + 4)                # Output is 7

# ii. Subtraction (-)
print('3 - 4 =', 4 - 3)                # Output is 1

# iii. Multiplication (*)
print('3 * 4 =', 3 * 4)                # Output is 12

# iv. Modulus (%)
print('3 % 4 =', 4 % 3)                # Output is 1

# v. Division (/)
print('3 / 4 =', 4 / 3)                # Output is 1.3333333333333333

# vi. Exponential (**)
print('3 ** 4 =', 3 ** 4)              # Output is 81

# vii. Floor Division (//)
print('3 // 4 =', 3 // 4)              # Output is 0
print('')                     

# 3. Write strings on the python interactive shell. The strings are the following:
print('STRINGS')

# i. Given Name
print("Given Name =", "Arvin")                        # Output is Arvin

# ii. Surname
print("Surname =", "Paguio")                          # Output is Paguio

# iii. Country
print("Country =", "Philippines")                     # Output is Philippines

# iv. String
print("String =", "I am enjoying 30 days of python")  # Output is I am enjoying 30 days of python
print('')

# 4. Check the data types of the following data:
print('CHECKING DATA TYPES')

# i. 10
print("type(10) =", type(10))                                                                  # Output is <class 'int'>

# ii. 9.8
print("type(9.8) =", type(9.8))                                                                # Output is <class 'float'>

# iii. 3.14
print("type(3.14) =", type(3.14))                                                              # Output is <class 'float'>

# iv. 4 - 4j
print("type(4 - 4j) =", type(4 - 4j))                                                          # Output is <class 'complex'>

# vi. ['Arvin','Python','Philippines']
print("type(['Arvin','Python','Philippines'] =", type(['Arvin','Python','Philippines']))       # Output is <class 'list'>

# vii. Your name
print("type(\"Arvin\") =", type("Arvin"))                                                      # Output is <class 'str'>

# viii. Family name
print("type(\"Paguio\") =", type("Paguio"))                                                    # Output is <class 'str'>

# ix. Your country
print("type(\"Philippines\") =", type("Philippines"))                                          # Output is <class 'str'>
print('')

# Exercises: Level 3

# 1. Write an example for different Python data types such as Number(Integer, Float, Complex), String, Boolean, List, Tuple, Set and Dictionary
print('DIFFERENT DATA TYPES')

# Integer
print("type(26) =", type(26))                               # Output is <class 'int'>

# Float
print("type(3.14) =", type(3.14))                           # Output is <class 'float'>

# Complex
print("type(3-4j) =", type(3-4j))                           # Output is <class 'complex'>

# String
print("type('Arvin') =", type('Arvin'))                     # Output is <class 'str'>

# Boolean
print("type(True) =", type(True))                           # Output is <class 'bool'>

# List
print("type([1,2,3] =", type([1,2,3]))                      # Output is <class 'list'>

# Tuple
print("type((3.14,2.1,3.3) =", type((3.14,2.1,3.3)))        # Output is <class 'tuple'>

# Set
print("type({1,2,3}) =", type({1,2,3}))                     # Output is <class 'set'>

# Dictionary
print("type({'name':'Arvin'}) =", type({'name':'Arvin'}))   # Output is <class 'dict'>
print('')

# 2. Find an Euclidian distance between (2, 3) and (10, 8)

# Let point p have cartesian coordinates (p1, p2)
p1 = float(2) # This point represent the 'X' axis of the first given point coordinate (2, 3)
p2 = float(3) # This point represent the 'Y' axis of the first given Point coordinate (2, 3)

# Let point q have cartesian coordinates (q1, q2)
q1 = float(10) # This point represent the 'X' axis of the first given point coordinate (10, 8)
q2 = float(8)  # This point represent the 'Y' axis of the first given point coordinate (10, 8)

# Euclidian Distance Formula For Two Dimensions
euclidian_distance = (((p1 - q1) ** 2)+((p2 - q2) ** 2)) ** 0.5

print('EUCLIDIAN DISTANCE')
print('The Euclidian distance between (2,3) & (10,8) is',euclidian_distance) #The Euclidian distance output between (2, 3) and (10, 8) is 9.433981132056603