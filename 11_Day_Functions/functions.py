# Day 11: 30 Days Of Python Programming

# Exercises: Level 1

# 1. Declare a function add_two_numbers. It takes two parameters and it returns a sum.
def add_two_numbers(num_one, num_two):
    return num_one + num_two
print('SUM OF TWO NUMBERS')
print(f'The sum of two number is {add_two_numbers(5, 2)}.')
print('')

# 2. Area of a circle is calculated as follows: area = π x r x r. Write a function that calculates area_of_circle.
def area_of_circle(radius):
    PI = 3.14
    return PI * radius * radius
print('AREA OF A CIRCLE')
print(f'The area of a circle is {area_of_circle(5)}.')
print('')

# 3.Write a function called add_all_nums which takes arbitrary number of arguments and sums all the arguments. Check if all the list items are number types. If not do give a reasonable feedback.
def add_all_nums(list_of_numbers):
    total = 0
    for i in list_of_numbers:
        if isinstance(i, (int, float)) == True:
            total += i
        else:
            return f'{i} is not number types it is {type(i)}.'
    return f'The total sum of arbitrary number is {total}.'
print('SUMMING ALL THE ARBITRARY NUMBER IN A LIST AND TELL IF IT IS NOT A NUMBER TYPES')
print(add_all_nums([1, 2, 3, 4, 'A']))
print('')

# 4. Temperature in °C can be converted to °F using this formula: °F = (°C x 9/5) + 32. Write a function which converts °C to °F, convert_celsius_to-fahrenheit.
def convert_celsius_to_fahrenheit(temperature_in_celcius):
    fahrenheit = (temperature_in_celcius * (9/5)) + 32
    return f'The value of {temperature_in_celcius} in fahrenheit is {fahrenheit}.'
print('CONVERSION OF CELCIUS TO FAHRENHEIT')
print(convert_celsius_to_fahrenheit(100))
print('')

# 5. Write a function called check-season, it takes a month parameter and returns the season: Autumn, Winter, Spring or Summer
print('SEASON CHECKER')
def check_season(month):
    Autumn = ['September','October','November']
    Winter = ['December','January','February']
    Spring = ['March','April','May']
    Summer = ['June','July','August']

    if month in Autumn:
        return 'The season is autumn'
    elif month in Winter:
        return 'The season is winter'
    elif month in Spring:
        return 'The season is spring'
    elif month in Summer:
        return 'The season is summer'
    else:
        return 'You input wrong value'   
    
print(check_season('July'))
print('')

# 6. Write a function called calculate_slope which return the slope of a linear equation
print('CALCULATE SLOPE')
def calculate_slope(x1,y1,x2,y2):
    slope = (y2-y1)/(x2-x1)
    return slope

print(f'The slope of a linear equation is {calculate_slope(1,2,3,4)}')
print('')

# 7. Quadratic equation is calculated as follows: ax² + bx + c = 0. Write a function which calculates solution set of a quadratic equation, solve_quadratic_eqn.
print('QUADRATIC EQUATION')
def solve_quadtratic_eqn(a,b,c):
    discriminant = (b**2) - (4 *a *c)                              # calculate the discriminant
    if discriminant > 0:
        return 'The quadratic function has two distinct real roots'
    elif discriminant == 0:
        return 'The quadratic function has one repeated real root'
    else:
        return 'The quadratic function has no real roots'

print(solve_quadtratic_eqn(1,2,3))
print('')

# 8. Declare a function named print_list. It takes a list as a parameter and it prints out each element of the list
print('PRINT EACH ELEMENT OF A LIST')
def print_list(list):
    for element in list:
        print(element)

print_list(['element_1', 'element_2', 'element_3'])            
print('')

# 9. Declare a function named reverse_list. It takes an array as a parameter and it returns the reverse of the array (use loops)
print('REVERSE ARRAY OF A LIST INT AND STRING')
def reverse_list (*array):
    for rev_array in array:
        return (rev_array[-1::-1])

print(reverse_list([1, 2, 3, 4, 5]))

def reverse_list1 (*array1):
    for rev_array1 in array1:
        return (rev_array1[-1::-1])

print(reverse_list1(["A", "B", "C"]))
print('')

# 10. Declare a function named capitalize_list_items. It takes a list as a parameter and it returns a capitalized list of items
print('CAPITALIZE LIST OF ITEMS')
def capitalize_list_items(*args):
    capitalized_list = []
    for sublist in args:
        for item in sublist:
            capitalized_list.append(item.upper())
        print(capitalized_list)

capitalize_list_items(['element_1', 'element_2', 'element_3'])
print('')

# 11. Declare a function named add_item. It takes a list and an item parameters. It returns a list with the item added at the end
print('ADD ITEM IN A LIST')
food_staff = ['Potato', 'Tomato', 'Mango', 'Milk'];
def add_item(foodlist,item):
    foodlist.append(item)                                        # Append the new item to the list
    return foodlist

print(add_item(food_staff,'Meat'))

numbers = [2, 3, 7, 9];
def add_item(numberlist,item):
    numberlist.append(item)
    return numberlist
print(add_item(numbers, 5))                                      # [2, 3, 7, 9, 5]
print('')

# 12. Declare a function named remove_item. It takes a list and an item parameters. It returns a list with the item removed from it
print('REMOVE ITEM IN A LIST')
food_staff = ['Potato', 'Tomato', 'Mango', 'Milk'];
def remove_item(foodlist,item):
    foodlist.remove(item)
    return foodlist

print(remove_item(food_staff, 'Mango'))                          # ['Potato', 'Tomato', 'Milk'];

numbers = [2, 3, 7, 9];
def remove_item(numberslist,item):
    numberslist.remove(item)
    return numberslist

print(remove_item(numbers, 3))                                   # [2, 7, 9]
print('')

# 13. Declare a function named sum_of_numbers. It takes a number parameter and it adds all the numbers in that range
print('SUM OF ALL NUMBERS')
def sum_of_numbers(number):
    i = 0
    for sum in range(number + 1):
        i += sum
    return i
print(sum_of_numbers(5))
print('')

# 14. Declare a function named sum_of_odds. It takes a number parameter and it adds all the odd numbers in that range
print('SUM OF ALL ODD NUMBERS')
def sum_of_odds (number):
    i = 0
    for sum in range(1,number+1,2):
        i += sum
    return i
print(sum_of_odds(100))
print('')

# 15. Declare a function named sum_of_even. It takes a number parameter and it adds all the even numbers in that range
print('SUM OF ALL EVEN NUMBERS')
def sum_of_even (number):
    i = 0
    for sum in range(0,number+1,2):
        i += sum
    return i
print(sum_of_even(100))
print('')

# Exercises: Level 2
# 8. Declare a function named print_list. It takes a list as a parameter and it prints out each element of the list.
def print_list(list_of_items):
    for i in list_of_items:
        print(i)
print('PRINT EACH ELEMENT IN LIST OF ITEMS')
print_list(['Arvin', 26, True])
print('')

# 9. Declare a function named reverse_list. It takes an array as a parameter and it returns the reverse of the array (use loops).
def reverse_list(list_of_numbers):
    result = []
    for i in range(len(list_of_numbers) - 1, -1, -1):
        result.append(list_of_numbers[i])
    return result
print(reverse_list([1, 2, 3, 4, 5]))

def reverse_list(list_of_letters):
    result = []
    for i in range(len(list_of_letters) - 1, -1, -1):
        result.append(list_of_letters[i])
    return result
print(reverse_list(["A", "B", "C"]))
print('')

# 10. Declare a function named capitalize_list_items. It takes a list as a parameter and it returns a capitalized list of items.
def capitalize_list_items(list_items):
    result = []
    for i in list_items:
        if isinstance(i, str):
            result.append(i.capitalize())
        else:
            result.append(i)
    return result

print('CAPITALIZE THE LIST OF ITEMS')
print(capitalize_list_items(['electronics engineer', 'civil engineer', True, 1, False, 'mechanical engineer']))
print('')

# 11. Declare a function named add_item. It takes a list and an item parameters. It returns a list with the item added at the end.
def add_item(food_staff, item):
    if item.capitalize() in food_staff:
        return f'The item you input is in the list of food staff:\n{food_staff}.'
    else:
        food_staff.append(item.capitalize())
        return f'This is the updated list of food staff:\n{food_staff}.'
    
food_staff = ['Potato', 'Tomato', 'Mango', 'Milk']

def add_item(numbers, item):
    if item in numbers:
        return f'The item you input is in the list of numbers:\n{numbers}.'
    else:
        numbers.append(item)
        return f'This is the updated list of number:\n{numbers}.'
    
numbers = [2, 3, 7, 9]

print('ADDING ITEM IN A LIST')
print(add_item(food_staff, 'Potato'))
print(add_item(numbers, 5))
print('')

# 12. Declare a function named remove_item. It takes a list and an item parameters. It returns a list with the item removed from it.
def remove_item(food_staff, item):
    if item.capitalize() not in food_staff:
        return f'The item you want to remove not in the list of food staff:\n{food_staff}.'
    else:
        food_staff.remove(item.capitalize())
        return f'This is the updated list of food staff:\n{food_staff}.'
    
food_staff = ['Potato', 'Tomato', 'Mango', 'Milk']

def remove_item(numbers, item):
    if item not in numbers:
        return f'The item you want to remove not in the list of numbers:\n{numbers}.'
    else:
        numbers.remove(item)
        return f'This is the updated list of number:\n{numbers}.'
    
numbers = [2, 3, 7, 9]

print('REMOVING ITEM IN A LIST')
print(remove_item(food_staff, 'Mango'))
print(remove_item(numbers, 3))
print('')

# 13. Declare a function named sum_of_numbers. It takes a number parameter and it adds all the numbers in that range.
def sum_of_numbers(number):
    total = 0
    for i in range(number + 1):
        total += i
    return f'The sum of {number} is {total}.'

print('SUM OF NUMBERS')
print(sum_of_numbers(5))  # 15
print(sum_of_numbers(10)) # 55
print(sum_of_numbers(100)) # 5050
print('')

# 14. Declare a function named sum_of_odds. It takes a number parameter and it adds all the odd numbers in that range.
def sum_of_odds(number):
    total = 0
    for i in range(1, number + 1, 2):
        total += i
    return f'The sum of odd number in {number} is {total}.'

print('SUM OF ODD NUMBERS')
print(sum_of_odds(5))
print('')

# 15. Declare a function named sum_of_even. It takes a number parameter and it adds all the even numbers in that - range.
def sum_of_evens(number):
    total = 0
    for i in range(0, number + 1, 2):
        total += i
    return f'The sum of even number in {number} is {total}.'

print('SUM OF EVEN NUMBERS')
print(sum_of_evens(5))
print('')

# Exercises: Level 2
# 1. Declare a function named evens_and_odds . It takes a positive integer as parameter and it counts number of evens and odds in the number.
def evens_and_odds(number):
    odd_number = []
    even_number = []
    for i in range(number + 1):
        if i % 2 == 0:
            even_number.append(i)
        else:
            odd_number.append(i)
    return f'The number of odds are {len(odd_number)}.\nThe number of evens are {len(even_number)}.'

print('EVEN AND ODD NUMBERS')
print(evens_and_odds(100))
print('')

# 2. Call your function factorial, it takes a whole number as a parameter and it return a factorial of the number.
def factorial(number):
    total = 1
    for i in range(number, 0, -1):
        total *= i
    return  f'The factorial of {number} is {total}.'
print('FACTORIAL')
print(factorial(5))
print('')

# 3. Call your function is_empty, it takes a parameter and it checks if it is empty or not.
def is_empty(value):
    if len(value) == 0:
        return 'The value you input is empty.'
    else:
        return 'The value you input is not empty.'
print('EMPTY PREDICTOR')
print(is_empty([1]))
print('')

# 4. Write different functions which take lists. They should calculate_mean, calculate_median, calculate_mode, calculate_range, calculate_variance, calculate_std (standard deviation)
def calculate_mean(numbers):
    if len(numbers) == 0:
        return 0                                                    # Handle the case where the list is empty to avoid division by zero
    sum_all_numbers = sum(numbers)
    mean = sum_all_numbers / len(numbers)
    return mean

print(calculate_mean([1, 2, 3, 4, 5]))                              #  Output: 3.0

def calculate_median(numbers):
    if len(numbers) == 0:
        return 0
    
    # Sort the list
    sorted_numbers = sorted(numbers)
    n = len(sorted_numbers)
    middle = n // 2
    
    # If the length is odd, return the middle element
    if n % 2 == 1:
        return sorted_numbers[middle]
    # If the length is even, return the average of the two middle elements
    else:
        return (sorted_numbers[middle - 1] + sorted_numbers[middle]) / 2

print(calculate_median([1, 2, 3, 4, 5]))                             # Output: 3
print(calculate_median([1, 2, 3, 4, 5, 6]))                          # Output: 3.5

# Exercises: Level 3
# 1. Write a function called is_prime, which checks if a number is prime.
def is_prime(number):
    if number <= 1:
        return f"This value {number} is not a prime number."
    
    for i in range(2, int(number ** 0.5) + 1):
        if number % i == 0:
            return f"This value {number} is not a prime number."
    
    return f"This value {number} is a prime number."

print("PRIME NUMBER CHECKER")
print(is_prime(1))
print('')

# 2. Write a functions which checks if all items are unique in the list.
def unique_checker(lst):
    if len(lst) == len(set(lst)):
        return "All items are unique in the list."
    else:
        return "Not all items are unique in the list."

print("CHECK IF ALL ITEMS IN LIST ARE UNIQUE")
print(unique_checker([1, 2, 'Arvin', 4, True]))
print('')

# 3. Write a function which checks if all the items of the list are of the same data type.
def same_data_type_checker_list(list):
    result = []
    for i in list:
        result.append(type(i))

    if len(set(result)) == 1:
        return 'All the items are the same data type.'
    else:
        return 'Not all the items are the same data type.'

print('DATA TYPE CHECKER IF THE CONTENT DATA TYPE OF A LIST IS THE SAME')
print(same_data_type_checker_list([1, 2, 'Arvin', 4, True]))
print('')

# 4. Write a function which check if provided variable is a valid python variable.
def valid_python_variable_checker(variable_name):
    if variable_name.isidentifier():
        return 'Your variable name is valid.'
    else:
        return 'Your variable name is invalid.'

print('PYTHON VARIABLE CHECKER')
print(valid_python_variable_checker('1number_one'))
print('')

# 5. Go to the data folder and access the countries-data.json file.
import json

with open("data/countries_data.json", "r", encoding="utf-8") as f:
    countries_data = json.load(f)

# i.  Create a function called the most_spoken_languages in the world. It should return 10 or 20 most spoken languages in the world in descending order.
def most_spoken_languanges(countries_data):
    result = []
    languages = []
    languages_clear = set()
    
    # collect all languages
    for i in countries_data:
        for language in i['languages']:
            languages_clear.add(language)
            languages.append(language)
    
    # count each language
    for j in languages_clear:
        language_num, language_name = languages.count(j), j
        result.append((language_num, language_name))
    
    result.sort(reverse=True)

    top_10 = result[:10]
    top_20 = result[:20]
        
    return f"Top 10 most spoken languages: {top_10}\n\nTop 20 most spoken languages: {top_20}"
print('MOST SPOKEN LANGUANGES')
print(most_spoken_languanges(countries_data))
print('')

# ii. Create a function called the most_populated_countries. It should return 10 or 20 most populated countries in descending order.
def most_populated_countries(countries_data):
    result = []
    for i in countries_data:
        name, population = i['name'], i['population']
        result.append((population, name))
    
    # Sort by population in descending order
    result.sort(reverse=True)
    
    # Top 10 and Top 20 slices
    top_10 = result[:10]
    top_20 = result[:20]
    
    return f"Top 10 most populated countries: {top_10}\n\nTop 20 most populated countries: {top_20}"

print('MOST POPULATED COUNTRIES')
print(most_populated_countries(countries_data))