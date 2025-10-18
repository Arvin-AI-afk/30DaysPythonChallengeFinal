# Exercises - Day 2

# Exercises: Level 1

# 1. Inside 30DaysOfPython create a folder called 02_Day_Variables_Built-in_functions. Inside this folder create a file named variables.py

# 2. Write a python comment saying 'Day 2: 30 Days of python programming'
# Day 2: 30 Days Of Python Programming

# 3. Declare a first name variable and assign a value to it
first_name = 'Arvin'                        

# 4. Declare a last name variable and assign a value to it
last_name  = 'Paguio'                       

# 5. Declare a full name variable and assign a value to it
full_name = 'Arvin O. Paguio'               

# 6. Declare a country variable and assign a value to it
country = 'Philippines'                     

# 7. Declare a city variable and assign a value to it
city = 'Lucena City'                        

# 8. Declare an age variable and assign a value to it
age = 24                                    

# 9. Declare a year variable and assign a value to it
year = 1999                                 

# 10. Declare a variable is_married and assign a value to it
is_married = False                        

# 11. Declare a variable is_true and assign a value to it
is_true = True                              

# 12. Declare a variable is_light_on and assign a value to it
is_light_on = True                          

# 13. Declare multiple variable on one line
favorite_sport, favorite_artist, birthday = 'Basketball', 'December Avenue', 26

# Exercises: Level 2

# 1. Check the data type of all your variables using type() built-in function
print('CHECKING THE DATA TYPE FROM SINGLE VARIABLE')
print("type(first_name) =", type(first_name))                          # Output is <class 'str'>
print("type(last_name) =", type(last_name))                            # Output is <class 'str'>
print("type(full_name) =", type(full_name))                            # Output is <class 'str'>
print("type(country) =", type(country))                                # Output is <class 'str'>
print("type(city) =", type(city))                                      # Output is <class 'str'>
print("type(year) =", type(year))                                      # Output is <class 'int'>
print("type(age) =", type(age))                                        # Output is <class 'int'>
print("type(is_married) =", type(is_married))                          # Output is <class 'bool'>
print("type(is_true) =", type(is_true))                                # Output is <class 'bool'>
print("type(is_light_on) =", type(is_light_on))                        # Output is <class 'bool'>
print("type(favorite_sport) =", type(favorite_sport))                  # Output is <class 'str'>
print("type(favorite_artist) =", type(favorite_artist))                # Output is <class 'str'>
print("type(birthday) =", type(birthday))                              # Output is <class 'int'>
print('')

# 2. Using the len() built-in function, find the length of your first name
print('COMPARING THE LENGTH OF FIRST NAME AND LAST NAME')
print('Length of first name is', len(first_name))                    # Output is 5
print('Length of last name is',len(last_name))                       # Output is 6


# 3. Compare the length of your first name and your last name
print('The number of first name letters is greater than the last name is', first_name > last_name)  # Output is False
print('The number of first name letters is less than the last name is',  first_name < last_name)    # Output is True
print('')

# 4. Declare 5 as num_one and 4 as num_two
num_one = 5
num_two = 4

# i. Add num_one and num_two and assign the value to a variable total
total = num_one + num_two                   # Adding variables

# ii. Subtract num_two from num_one and assign the value to a variable diff
diff = num_two - num_one                    # Subtracting variables

# iii. Multiply num_two and num_one and assign the value to a variable product
product = num_two * num_one                 # Multiplying variables

# iv. Divide num_one by num_two and assign the value to a variable division
division = num_one / num_two                # Dividing variables

# v. Use modulus division to find num_two divided by num_one and assign the value to a variable remainder
remainder = num_two % num_one               # Getting the remainder of two variables after dividing it

# vi. Calculate num_one to the power of num_two and assign the value to a variable exp
exp = num_one ** num_two                    # Exponent of num one raise to num two

# vii. Find floor division of num_one by num_two and assign the value to a variable floor_division
floor_division = num_one // num_two         # Floor division of num one by num two 

# 5. The radius of a circle is 30 meters
print('AREA OF A CIRCLE AND CIRCUMFERENCE OF A CIRCLE ')

# i. Take radius as user input and calculate the area
radius = float(input('Input the value of radius: '))            # Input radius
pi = 3.141592653589793238462643383279502884197                  # Constant value pi

# ii. Calculate the area of a circle and assign the value to a variable name of area_of_circle
area_of_circle = pi * radius ** 2                               # Area of the circle formula

# iii. Calculate the circumference of a circle and assign the value to a variable name of circum_of_circle
circum_of_circle = 2 * pi * radius                              # Circumference formula
print('Area of a circle is', area_of_circle)                    # Output 2827.4333882308138
print('Circumference of a circle is', circum_of_circle)         # Output 188.49555921538757
print('')

# 6. Use the built-in input function to get first name, last name, country and age from a user and store the value to their corresponding variable names
print('INFORMATION')                                           
first_name = str(input('First Name: '))                         # First name
last_name = str(input('Last Name: '))                           # Last name
country = str(input('Country: '))                               # Country
age = int(input('Age: '))                                       # Age

# 7. Run help('keywords') in Python shell or in your file to check for the Python reserved words or keywords
print('HELP FUNCTION')
help('keywords')                                                # Reserved words or keywords