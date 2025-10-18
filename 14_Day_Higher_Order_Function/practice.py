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
print('USING MAP, FILTER AND REDUCE IN DEFINE FUNCTION')
def square(x):
    return x ** 2

result = map(square, numbers)
print(f'MAP: {list(result)}')

def even(x):
    return x % 2 == 0

result = filter(even, numbers)
print(f'FILTER: {list(result)}')

from functools import reduce
def sum(x, y):
    return x + y

result = reduce(sum, numbers)
print(f'REDUCE: {result}')
print('')

# 4. Use for loop to print each country in the countries list.
print('COUNTRIES')
for country in countries:
    print(country)
print('')

# 5. Use for to print each name in the names list.
print('NAMES')
for name in names:
    print(name)
print('')

# 6. Use for to print each number in the numbers list.
print('NUMBERS')
for number in numbers:
    print(number)
print('')

# Exercises: Level 2

# 1. Use map to create a new list by changing each country to uppercase in the countries list.
print('LIST OF UPPERCASE COUNTRY')
uppercase_countries = map(lambda country : country.upper(), countries)
print(list(uppercase_countries))
print('')

# 2. Use map to create a new list by changing each number to its square in the numbers list.
print('LIST OF SQUARE NUMBERS')
square_numbers = map(lambda number : number ** 2, numbers)
print(list(square_numbers))
print('')

# 3. Use map to change each name to uppercase in the names list.
print('LIST OF UPPERCASE NAME')
uppercase_names = map(lambda name : name.upper(), names)
print(list(uppercase_names))
print('')

# 4. Use filter to filter out countries containing 'land'.
print('COUNTRIES CONTAINING "LAND"')
coutries_containing_land = filter(lambda country : 'land' in country, countries)
print(list(coutries_containing_land))
print('')

# 5. Use filter to filter out countries having exactly six characters.
print('LIST OF COUNTRIES EXACTLY SIX CHARACTERS')
countries_six_characters = filter(lambda country : len(country) == 6, countries)
print(list(countries_six_characters))
print('')

# 6. Use filter to filter out countries containing six letters and more in the country list.
print('LIST OF COUNTRIES CONTAINING SIX LETTERS OR MORE')
countries_six_characters_or_more = filter(lambda country : len(country) >= 6, countries)
print(list(countries_six_characters_or_more))
print('')

# 7. Use filter to filter out countries starting with an 'E'.
print('LIST OF COUNTRIES THAT START WITH LETTER "E"')
countries_start_with_letter_E = filter(lambda country : country[0] == 'E', countries)
print(list(countries_start_with_letter_E))
print('')

# 8. Chain two or more list iterators (eg. arr.map(callback).filter(callback).reduce(callback)).
print('CHAIN TWO OR MORE LIST ITERATORS USING MAP, FILTER, AND REDUCE')
from functools import reduce

def add_two_numbers(num_one, num_two):
    return num_one + num_two

def string_to_int(function):
    def wrapper():
        func = function()
        list_of_int_numbers = map(lambda number : int(number), func)
        return list(list_of_int_numbers)
    return wrapper

def list_of_odd_numbers(function):
    def wrapper():
        func = function()
        list_of_odd_numbers = filter(lambda number : number % 2 != 0, func)
        return list(list_of_odd_numbers)
    return wrapper

def list_of_sum_odd_numbers(function):
    def wrapper():
        func = function()
        sum_of_odd_numbers = reduce(add_two_numbers, func)
        return sum_of_odd_numbers
    return wrapper

def list_of_even_numbers(function):
    def wrapper():
        func = function()
        list_of_even_numbers = filter(lambda number : number % 2 == 0, func)
        return list(list_of_even_numbers)
    return wrapper

def list_of_sum_even_numbers(function):
    def wrapper():
        func = function()
        sum_of_even_numbers = reduce(add_two_numbers, func)
        return sum_of_even_numbers
    return wrapper

@list_of_sum_odd_numbers
@list_of_odd_numbers
@string_to_int
def list_of_string_numbers():
    return ['1', '2', '3', '4', '5', '6', '7', '8', '9', '10']
print(f'SUM OF ODD NUMBERS: {list_of_string_numbers()}')

@list_of_sum_even_numbers
@list_of_even_numbers
@string_to_int
def list_of_string_numbers():
    return ['1', '2', '3', '4', '5', '6', '7', '8', '9', '10']
print(f'SUM OF EVEN NUMBERS: {list_of_string_numbers()}')
print('')

# 9. Declare a function called get_string_lists which takes a list as a parameter and then returns a list containing only string items.
print('LIST OF STRING IN A LIST')
random_list = ['string_one', 3.14, True, False, 'string_two', 1, 'string_three']
result = []

def get_string_lists(random_list):
    for index in random_list:
        if isinstance(index, str) == True:
            result.append(index)
    return result

list_containing_only_string = get_string_lists(random_list)
print(list_containing_only_string)
print('')

# 10. Use reduce to sum all the numbers in the numbers list.
print('SUM OF ALL NUMBERS IN THE NUMBERS LIST')
from functools import reduce

def add_two_numbers(x, y):
    return x + y

sum_all_the_numbers = reduce(add_two_numbers, numbers)
print(sum_all_the_numbers)
print('')

# 11. Use reduce to concatenate all the countries and to produce this sentence: Estonia, Finland, Sweden, Denmark, Norway, and Iceland are north European countries.
print('CONCATENATED LIST OF COUNTRIES AND PRODUCE SENTENCE')
def format_countries(accumulated, country):
    return f"{accumulated}, {country}" if country != countries[-1] else f"{accumulated} and {country}"

countries = ['Estonia', 'Finland', 'Sweden', 'Denmark', 'Norway', 'Iceland']

sentence = reduce(format_countries, countries)
print(f"{sentence} are north European countries.")
print('')

# 12. Declare a function called categorize_countries that returns a list of countries with some common pattern (you can find the countries list in this repository as countries_data.py(eg 'land', 'ia', 'island', 'stan')).

# 13. Create a function returning a dictionary, where keys stand for starting letters of countries and values are the number of country names starting with that letter.

# 14. Declare a get_first_ten_countries function - it returns a list of first ten countries from the countries.js list in the data folder.

# 15. Declare a get_last_ten_countries function that returns the last ten countries in the countries list.


# Exercises: Level 3
# 1. Use the countries_data.py (https://github.com/Asabeneh/30-Days-Of-Python/blob/master/data/countries-data.py) file and follow the tasks below:
# i. Sort countries by name, by capital, by population.
# ii. Sort out the ten most spoken languages by location.
# iii. Sort out the ten most populated countries.


    
