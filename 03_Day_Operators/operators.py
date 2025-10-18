# Exercises - Day 3

# 1. Declare your age as integer variable
age = int(24)                                                                       # Int (negative, positive, and zero)

# 2. Declare your height as a float variable
height = float(167.64)                                                              # In cm measurement

# 3. Declare a variable that store a complex number
complex_num = complex(1 + 3j)                                                       # Complex number

# 4. Write a script that prompts the user to enter base and height of the triangle and calculate an area of this triangle (area = 0.5 x base_triangle x height_triangle)
print('AREA OF A TRIANGLE')
base_triangle = int(input('Enter base: '))
height_triangle = int(input('Enter height: '))

area = int(0.5 * (base_triangle) * (height_triangle))                               # Area of a triangle formula
print('The area of the triangle is', area)                                          # Output int format
print('')  

# 5. Write a script that prompts the user to enter side a, side b, and side c of the triangle. Calculate the perimeter of the triangle (perimeter = a + b + c)
print('PERIMETER OF A TRIANGLE')
a = int(input('side a: '))
b = int(input('side b: '))
c = int(input('side c: '))

perimeter_triangle = int(a + b + c)                                                  # Perimeter of a triangle formula
print('Perimeter of the triangle is', perimeter_triangle)                            # Output int format
print('')

# 6. Get length and width of a rectangle using prompt. Calculate its area (area = length x width) and perimeter (perimeter = 2 x (length + width))
print('AREA & PERIMETER OF A RECTANGLE')
length_rectangle = int(input('Length: '))
width_rectangle = int(input('Width: '))

area_rectangle = length_rectangle * width_rectangle                                  # Area of a rectangle formula
perimeter_rectangle = 2 * (length_rectangle * width_rectangle)                       # Perimeter of a rectangle formula
print('The area of a rectangle is', area_rectangle)                                  # Output int format
print('The perimeter of a rectangle is', perimeter_rectangle)                        # Output int format
print('')

# 7. Get radius of a circle using prompt. Calculate the area (area = pi x r x r) and circumference (c = 2 x pi x r) where pi = 3.14
print('AREA & CIRCUMFERENCE OF A CIRCLE')
pi = 3.14                                                                            # Constant value
radius = float(input('Radius: '))

area_circle = pi * (radius ** 2)                                                     # Area of a circle formula
circumference_circle = 2 * pi * radius                                               # Circumference of a circle formula
print('The area of a circle is', area_circle)                                        # Output float format
print('The circumference of a circle is', circumference_circle)                      # Output float format
print('')

# 8. Calculate the slope, x-intercept and y-intercept of y = 2x -2
print('SLOPE, X-INTERCEPT AND Y-INTERCEPT OF y = 2x -2')
x1 = int(0)
y2 = int(0) 
y1_intercept = int((2 * x1) - 2)                                            # Y formula
x2_intercept = int((y2 + 2) / 2)                                            # X derive formula
slope = int((y2 - y1_intercept) / (x2_intercept - x1))                      # Slope formula using rise over run           

print(f'y intercept is ({x1},{y1_intercept})')                              # Output is (0,-2)
print(f'x intercept is ({x2_intercept}, {y2})')                             # Output is (1, 0)
print('The slope is', slope)                                                # Output is 2
print('')

# 9. Slope is (m = y2-y1/x2-x1). Find the slope and Euclidean distance between point (2, 2) and point (6,10)
print('SLOPE AND EUCLIDIEAN DISTANCE BETWEEM POINT (2, 2) AND POINT (6, 10)')
p1 = int(2)
q1 = int(2)
p2 = int(6)
q2 = int(10)

slope = int((q2 - q1) / (p2 - p1))                                      # Slope formula
euclidian_distance = int((((p1-q1)**2)+((p2-q2)**2)) ** 0.5)            # Euclidian distance formula
print('The slope is', slope)                                            # Output is 2
print('The Euclidian distance is', euclidian_distance)                  # Output is 4
print('')

# 10. Compare the slopes in tasks 8 and 9
print('COMPARISON SLOPE OF TASK 8 & 9')
if slope > slope:
    print('The slope in task 8 is greater than to the slope in task 9')
elif slope < slope:
    print('The slope in task 8 is less than to the slope in task 9')
else:
    print('The slope in task 8 is equal to the slope in task 9')
print('')

# 11. Calculate the value of y (y = x² + 6x + 9). Try to use different x values and figure out at what x value y is going to be 0.
print('FINDING THE X-VALUE THAT MAKES THE EQUATION Y = x² + 6x + 9 EQUAL TO ZERO')
x = int(input('Input value of x that make this equation y = x² + 6x + 9 equal to zero : ')) # -3 is the value that make 'y' equal to 0
y = int(x**2 + 6*x + 9)

if y == 0:
    print('Your input values are correct, which indicates that you have entered the factors of the equation where the y-value equals 0')
else:
    print('Try different values of x, such as -4, -3, -2, -1, 0, 1, ...')
print('')

# 12. Find the length of 'python' and 'dragon' and make a falsy comparison statement
print('FALSY COMPARISON OF LENGTH OF PYTHON WORD & DRAGON WORD')
str_one = len('python')
str_two = len('dragon')

if str_one != str_two:
    print('The number of letters in the word "Python" is equal to the number of letters in the word "dragon"')
else:
    print('The number of letters in the word "Python" is not equal to the number of letters in the word "dragon"')
print('')

# 13. Use and operator to check if 'on' is found in both 'python' and 'dragon'
print('CHECKING IF THE WORD "on" APPEARS IN BOTH "python" and "dragon" USING THE "and" OPERATOR')
if 'on' in 'python' and 'dragon':
    print('on word found in both word')
else:
    print('doesn`t found any same word')
print('')

# 14. I hope this course is not full of jargon. Use in operator to check if jargon is in the sentence.
print('CHECKING FOR THE WORD "jargon" IN THE SENTENCE USING "in" OPERATOR: "I hope this course is not full of jargon"')
if 'jargon' in 'I hope this course is not full of jargon':
    print('There is a jargon word in the sentence')
else:
    print('There is no jargon word in the sentence')
print('')

# 15. There is no 'on' in both dragon and python
print('VERIFYING THE ABSENCE OF "on" IN BOTH "dragon" AND "python"')
print('There is no on in both dragon and python:','on' not in 'dragon' and 'python')
print('')

# 16. Find the length of the text python and convert the value to float and convert it to string
print('FINDING THE LENGTH OF "python" AND CONVERTING IT TO FLOAT AND STRING')
length_python = len('python')
float_python = float(length_python)
string_python = str(length_python)
print('Length Python:',length_python,'Float Python:',float_python, 'String Python:',string_python)
print('')

# 17. Even numbers are divisible by 2 and the remainder is zero. How do you check if a number is even or not using python?
print('CHECKING IF A REAL NUMBER IS DIVISIBLE BY 2 USING PYTHON')
your_number = int(input('Enter Your Number: '))
remainder = your_number % 2
if remainder == 0:
    print('It is divisible by 2')
else:
    print('It is not divisible by 2')
print('')

# 18. Check if the floor division of 7 by 3 is equal to the int converted value of 2.7
print('COMPARING THE FLOOR DIVISION OF 7 BY 3 WITH THE INTEGER CONVERSION OF 2.7')
floor_div = 7 // 3
int_num = int(2.7)
print('7 // 3 == int(2.7):', 7 // 3 == int(2.7))
print('')

# 19. Check if type of '10' is equal to type of 10
print('COMPARING THE TYPE OF "10" WITH THE TYPE OF 10')
print('Type of "10" is equal to type of 10:','10' == 10)                    # Output is False
print('')

# 20. Check if int('9.8') is equal to 10
print('CHECKING IF int(\'9.8\') IS EQUAL TO 10')
print('int("9.8") is equal to 10:', '9.8' == 10)                            # Output is False
print('')

# 21. Write a script that prompts the user to enter hours and rate per hour. Calculate pay of the person?
print('CALCULATING WEEKLY EARNINGS BASED ON HOURS WORKED AND RATE PER HOUR')
hours = int(input('Enter hours: '))
rate_per_hours = int(input('Enter rate per hour: '))
weekly_earning = hours * rate_per_hours                                     # Weekly earning formula
print('Your weekly earning is ',weekly_earning)
print('')

# 22. Write a script that prompts the user to enter number of years. Calculate the number of seconds a person can live. Assume a person can live hundred years
print('CALCULATING THE NUMBER OF SECONDS A PERSON HAS LIVED BASED ON YEARS')
number_years = int(input('Enter number of years you have lived: '))          
days = number_years * 365                                                   # Convertion of years to days
hours = days * 24                                                           # Convertion of days to hours
minutes = hours * 60                                                        # Convertion of hours to minutes
seconds = minutes * 60                                                      # Convertion of minutes to seconds
print('You have lived for', seconds ,'seconds.')
print('')

# 23. Write a Python script that displays the following table
print('DISPLAYING A POWER TABLE IN PYTHON') 
print(' 1 1 1 1 1 \n 2 1 2 4 8 \n 3 1 3 9 27 \n 4 1 4 16 64 \n 5 1 5 25 125')