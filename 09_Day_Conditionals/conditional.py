# Day 9: 30 Days Of Python Programming

# 1. Get user input using input(“Enter your age: ”). If user is 18 or older, give feedback: You are old enough to drive. If below 18 give feedback to wait for the missing amount of years. Output:
print('DRIVING AGE ELIGIBILITY CHECKER')
# Ask the user for their age
age = input("Enter your age: ")

# Validate if the input is a number
if not age.isdigit():
    print("Invalid input. Please enter a valid number.")
else:
    age = int(age)

    if age < 0:
        print("Age cannot be negative.")
    elif age >= 18:
        print("You are old enough to learn to drive.")
    else:
        lacking_years = 18 - age
        print(f"You need {lacking_years} more years to learn to drive.")
print('')

# 2. Compare the values of my_age and your_age using if … else. Who is older (me or you)? Use input(“Enter your age: ”) to get the age as input. You can use a nested condition to print 'year' for 1 year difference in age, 'years' for bigger differences, and a custom text if my_age = your_age. Output:
print('WHO\'S OLDER? AGE DIFFERNECE CHECKER')
your_age = int(input('Enter your age: '))
my_age = 26
age_difference = abs(my_age - your_age)

if my_age > your_age:
    print(f'You are {age_difference} years younger than me.')
else:
    print(f'You are {age_difference} years older than me.')
print('')

# 3. Get two numbers from the user using input prompt. If a is greater than b return a is greater than b, if a is less b return a is smaller than b, else a is equal to b. Output:
print('COMPARE TWO NUMBERS AND DISPLAY THE RELATIONSHIP')
num_1 = int(input('Enter number one: '))
num_2 = int(input('Enter number two: '))

if num_1 > num_2:
    print(f'{num_1} is greater than {num_2}')
elif num_1 < num_2:
    print(f'{num_1} is less than {num_2}')
else:
    print(f'{num_1} is equal {num_2}')
print('')

# Exercises: Level 2
# 1. Write a code which gives grade to students according to theirs scores:
print('GRADE CLASSIFICATION PROGRAM')
grade = int(input('Enter your grade: '))
if grade >= 90 and grade <= 100:
    print('Your grade is A') 
elif grade >= 80 and grade <= 89:
    print('Your grade is B')
elif grade >= 70 and grade <= 79:
    print('Your grade is C')
elif grade >= 60 and grade <= 69:
    print('Your grade is D')
elif grade >= 50 and grade <= 59:
    print('Your grade is E')
elif grade >= 0 and grade <= 49:
    print('Your grade is F')
else:
    print('You input invalid value.')
print('')

# 2. Check if the season is Autumn, Winter, Spring or Summer. If the user input is: September, October or November, the season is Autumn. December, January or February, the season is Winter. March, April or May, the season is Spring June, July or August, the season is Summer.
print('DETERMINE THE SEASON BASED ON MONTH INPUT')
month = (input('Enter month: '))
if month.lower() in ['september', 'october', 'november']:
    print(f'{month} is the season of Autumn')
elif month.lower() in ['december', 'january', 'february']:
    print(f'{month} is the season of Winter')
elif month.lower() in ['march', 'april', 'may']:
    print(f'{month} is the season of Spring')
elif month.lower() in ['june', 'july', 'august']:
    print(f'{month} is the season of Summer')
else:
    print(f'This value you input {month} is invalid or misspelled.')
print('')

# 3. The following list contains some fruits:
fruits = ['banana', 'orange', 'mango', 'lemon']

# If a fruit doesn't exist in the list add the fruit to the list and print the modified list. If the fruit exists print('That fruit already exist in the list')
print('FRUIT LIST UPDATER')
fruit = input('Enter fruit name: ')

if fruit in fruits:
    print('That fruit already exist in the list')
else:
    fruits.append(fruit)
    print(f'This is the modified list: {fruits}')
print('')

# Exercises: Level 3
person= {
    'first_name': 'Asabeneh',
    'last_name': 'Yetayeh',
    'age': 250,
    'country': 'Finland',
    'is_married': True,
    'skills': ['JavaScript', 'React', 'Node', 'MongoDB', 'Python'],
    'address': {
        'street': 'Space street',
        'zipcode': '02210'
    }
    }

# i.   Check if the person dictionary has skills key, if so print out the middle skill in the skills list.
print('CHECK AND RETRIEVE MIDDLE SKILL FROM A DICTIONARY')
if 'skills' in person:
    print(f'The middle skill of the person is {person['skills'][round((len(person['skills']) / 2) - 1)]}.')
else:
    print("'skills' is not in person key.")
print('')

# ii.  Check if the person dictionary has skills key, if so check if the person has 'Python' skill and print out the result.
print('CHECK FOR A SPECIFIC SKILL IN A PERSON DICTIONARY')
if 'Python' in person['skills']:
    print(f'The person have a skill of Python.')
else:
    print('The person doesn\'t have Python skill.')
print('')

# iii. If a person skills has only JavaScript and React, print('He is a front end developer'), if the person skills has Node, Python, MongoDB, print('He is a backend developer'), if the person skills has React, Node and MongoDB, Print('He is a fullstack developer'), else print('unknown title') - for more accurate results more conditions can be nested!
print('DETERMINE DEVELOPER ROLE BASED ON SKILLS')
if 'React' in person['skills'] and 'Node' in person['skills']:
    if 'MongoDB' in person['skills']:
        print('He is a fullstack developer.')
elif 'JavaScript' in person['skills'] and 'React' in person['skills']:
    print('He is a front end developer.')
elif 'Python'in person['skills'] and 'MongoDB' in person['skills']:
    if 'Node' in person['skills']:
        print('He is a backend developer.')
else:
    print('unknown title.')
print('')

# iv.  If the person is married and if he lives in Finland, print the information in the following format:
print('CHECK MARITAL STATUS AND LOCATION IN A PERSON DICTIONARY')
if person['is_married'] == True and person['country'] == 'Finland':
    print(f'{person["first_name"] + ' ' + person["last_name"]} lives in {person["country"]}. He is married.')
else:
    print('The person country and civil status is not match to the requirements.')