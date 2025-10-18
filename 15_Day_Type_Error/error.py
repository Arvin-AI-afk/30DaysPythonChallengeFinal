# Day 15: 30 Days Of Python Programming

# 1. Open you python interactive shell and try all the examples covered in this section.

# SyntaxError
# Example 1: SyntaxError
# print 'hello world'
# SyntaxError: Missing parentheses in call to 'print'. Did you mean print('hello world')?
print('hello world')    # hello world

# NameError
# print(age)
# NameError: name 'age' is not defined
age = 25
print(age)

# IndexError
numbers = [1, 2, 3, 4, 5]
# print(numbers[5])
# IndexError: list index out of range

# ModuleNotFoundError
#import maths
# ModuleNotFoundError: No module named 'maths'
import math

# AttributeError
# print(math.PI)
# AttributeError: module 'math' has no attribute 'PI'
print(math.pi)

# KeyError
user = {'name': 'Asab', 'age': 250, 'country': 'Finland'}
print(user['name'])
# print(users['county'])  
print(user['country'])

# TypeError
# 4 + '3'
# TypeError: unsupported operand type(s) for +: 'int' and 'str'
print(4 + int('3'))
print(4 + float('3'))

# ImportError
# from math import power
# ImportError: cannot import name 'power' from 'math'
from math import pow
print(pow(2, 3))

# ValueError
# print(int('12a'))
# ValueError: invalid literal for int() with base 10: '12a'

# ZeroDivisionError
# print(1/0)
# ZeroDivisionError: division by zero