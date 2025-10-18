# Day 14: 30 Days Of Python Programming

countries = ['Estonia', 'Finland', 'Sweden', 'Denmark', 'Norway', 'Iceland']
names = ['Asabeneh', 'Lidiya', 'Ermias', 'Abraham']
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

# Exercises: Level 1
# 1. Explain the difference between map, filter, and reduce.
# map - transform every element
# filter - keep some elements
# reduce - collapse all elements into one

# 2. Explain the difference between higher order function, closure and decorator.
# HOF - function that works with other functions
# Closure - function that "remembers" variables from outer scope
# Decorator - closure + syntactic sugar for wrapping functions

# 3. Define a call function before map, filter or reduce, see examples.

# 4. Use for loop to print each country in the countries list.
for country in countries:
    print(country)

# 5. Use for to print each name in the names list.
for name in names:
    print(name)

# 6. Use for to print each number in the numbers list.
for number in numbers:
    print(number)

# Exercises: Level 2

# 1. Use map to create a new list by changing each country to uppercase in the countries list
upper_case_countries = map(lambda country: country.upper(), countries)
print(list(upper_case_countries))

# 2. Use map to create a new list by changing each number to its square in the numbers list
square_number = map(lambda number: number * number, numbers)
print(list(square_number))

# 3. Use map to change each name to uppercase in the names list
upper_case_name = map(lambda name: name.upper(), names)
print(list(upper_case_name))

# 4. Use filter to filter out countries containing 'land'.
contain_land = filter(lambda with_land: 'land' in with_land, countries)
print(list(contain_land))

# 5. Use filter to filter out countries having exactly six characters.
six_characters = filter(lambda six_char: len(six_char) == 6, countries)
print(list(six_characters))

# 6. Use filter to filter out countries containing six letters and more in the country list.
six_more_characters = filter(lambda six_more_char: len(six_more_char) >= 6, countries)
print(list(six_more_characters))

# 7. Use filter to filter out countries starting with an 'E'
count_start_E = filter(lambda E_start: 'E' == E_start[0], countries)
print(list(count_start_E))