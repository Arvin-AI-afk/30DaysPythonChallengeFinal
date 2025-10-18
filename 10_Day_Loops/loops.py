# Day 10: 30 Days Of Python Programming

# Exercises: Level 1
# 1. Iterate 0 to 10 using for loop, do the same using while loop
print('ITERATE 0 TO 10 USING FOR LOOP')
for number in range(0, 11, 1):
    print(number)                                                          
print('')

print('ITERATE 0 TO 10 USING WHILE LOOP')
count = 0
while count < 11:
    print (count)
    count = count + 1
print('')

# 2. Iterate 10 to 0 using for loop, do the same using while loop
print('ITERATE 10 TO 0 USING FOR LOOP')
for numbers in range(10,-1,-1):
    print(numbers)
print('')

print('ITERATE 10 TO 0 USING WHILE LOOP')
count = 10
while count > -1:
    print(count)
    count = count - 1
print('')

# 3. Write a loop that makes seven calls to print(), so we get on the output the following triangle:
print('HASHTAG TRIANGLE')
for iterator in range(1, 8, 1):                                          # It start with 1 so it will not print empty space
    print(iterator * '#')                                                # It will print one hashtag increment by 1 line by line and it is stop in 7 line and 7 hashtag
print('')

# 4. Use nested loops to create the following:
print('HASHTAG 8 x 8')
for i in range(9):
    for j in range(8):
        print('#', end='')
    print()
print('')

# 5. Print the following pattern:
print('SQUARE OF A NUMBER')
for square in range(11):                                                # Range 0-10 the value of 11 will not execute
    print(f'{square} x {square} = {square ** 2}')
print('')

# 6. Iterate through the list, ['Python', 'Numpy','Pandas','Django', 'Flask'] using a for loop and print out the items
print('EACH ITEM IN THE LIST')
lst = ['Python', 'Numpy','Pandas','Django', 'Flask']
for lang in lst:
    print(lang)
print('')  

# 7. Use for loop to iterate from 0 to 100 and print only even numbers
print('0 TO 100 EVEN NUMBERS ONLY')
for iterate in range(0, 101, 1):
    if iterate % 2 == 0:
        print(iterate)
print('')

# 8. Use for loop to iterate from 0 to 100 and print only odd numbers
print('0 TO 100 ODD NUMBERS ONLY')
for iterate in range(0, 101, 1):
    if iterate % 2 != 0:
        print(iterate)
print('')

# Exercises: Level 2
# 1. Use for loop to iterate from 0 to 100 and print the sum of all numbers "The sum of all numbers is 5050."
print('THE SUM OF ALL NUMBERS 0 TO 100')
counter = 0
for number in range (101):
    counter += number
print(f'The sum of all numbers is {counter}.')
print('')

#2. Use for loop to iterate from 0 to 100 and print the sum of all evens and the sum of all odds "The sum of all evens is 2550. And the sum of all odds is 2500."
print('THE SUM OF ALL EVENS 0 TO 100 AND SUM OF ALL ODDS 0 TO 100')
count_even = 0
count_odd = 0
for iterator in range(0, 101, 1):
    if iterator % 2 == 0:
        count_even = count_even + iterator
    else:
        count_odd = count_odd + iterator

print(f'The sum of all evens is {count_even}. And the sum of all odds is {count_odd}')
print('')

# Exercises: Level 3
# 1. Go to the data folder and use the countries.py file. Loop through the countries and extract all the countries containing the word land
import countries

print('ALL THE COUNTRIES CONTAINING THE WORD LAND')
for word in countries.countries:
    if 'land' in word:                                          # It check each item in a list if it have a word land
        print(word)
print('')

# 2. This is a fruit list, ['banana', 'orange', 'mango', 'lemon'] reverse the order using loop
print('REVERSE ITEM IN THE FRUIT LIST')
list_fruit = ['banana', 'orange', 'mango', 'lemon']
reverse_list_fruit = []
for i in range(len(list_fruit)-1, -1, -1):
    reverse_list_fruit.append(list_fruit[i])
print(reverse_list_fruit)

# 3. Go to the data folder and use the countries_data.py file
import countries_data

# i. What are the total number of languages in the data
print('TOTAL NUMBER OF LANGUAGES')
languages = set()                                               # Initialize a set to store unique languages

for country in countries_data.countries_data:                   # Iterate through each country in the data
    if 'languages' in country:                                  # Check if the 'languages' key is in the country dictionary
        for language in country['languages']:                   # Iterate through the list of languages for this country
            languages.add(language)

print(f"The total number of languanges is {len(languages)}")
print('')

# ii. Find the ten most spoken languages from the data
print("TEN MOST SPOKEN LANGUAGES")
result = []
languages_list = []

# Collect all languages from countries_data
for data in countries_data.countries_data:
    for language in data["languages"]:
        languages_list.append(language)

# Create a set AFTER filling languages_list
languages_set = set(languages_list)

# Count occurrences of each language
for count_language in languages_set:
    language, number = count_language, languages_list.count(count_language)
    result.append((language, number))

# Sort by count, highest first
result.sort(key=lambda x: x[1], reverse=True)

# Print top 10
for language, number in result[:10]:
    print(f"{language}: {number}")
print('')


# iii. Find the 10 most populated countries in the world
print("TEN MOST POPULATED COUNTRIES")

country_population_list = []

# Iterate through the countries data and collect the name and population
for data in countries_data.countries_data:
        country_population_list.append((data["name"], data["population"]))

# Sort the list by population in descending order
country_population_list.sort(key=lambda x: x[1], reverse=True)

# Print the top 10 countries with their population
for country, population in country_population_list[:10]:
    print(f"{country}: {population}")