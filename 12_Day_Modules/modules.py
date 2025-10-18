# Day 12: 30 Days Of Python Programming

# Exercises: Level 1

# 1. Write a function which generates a six digit/character  random_user_id.
import random
import string

def random_user_id(length):
    result = []
    str = string.ascii_letters
    dig = string.digits

    for i in range(length):
        if i % 2 == 0:
            result.append(str[random.randint(0, len(str) - 1)])
        else:
            result.append(dig[random.randint(0, len(dig) - 1)])
    return ''.join(result)

print(random_user_id(7))


# 2. Modify the previous task. Declare a function named user_id_gen_by_user. It doesn’t take any parameters but it takes two inputs using input(). One of the inputs is the number of characters and the second input is the number of IDs which are supposed to be generated.
import random
import string

def user_id_gen_by_user():
    input_line = input("user input: ")
    num_chars, num_ids = input_line.split()
    num_chars = int(num_chars)
    num_ids = int(num_ids)

    pool = string.ascii_letters + string.digits

    result = []
    for _ in range(num_ids):
        user_id = ''.join(random.choice(pool) for _ in range(num_chars))
        result.append('#' + user_id)

    return '\n'.join(result)

# Example usage
print(user_id_gen_by_user())

# 3. Write a function named rgb_color_gen. It will generate rgb colors (3 values ranging from 0 to 255 each).
def rgb_color_gen():
    red = random.randint(0, 255)
    green = random.randint(0, 255)
    blue = random.randint(0, 255)
    return f'rgb({red}, {green}, {blue})'

print(rgb_color_gen())

# Exercises: Level 2
# 1. Write a function list_of_hexa_colors which returns any number of hexadecimal colors in an array (six hexadecimal numbers written after #. Hexadecimal numeral system is made out of 16 symbols, 0-9 and first 6 letters of the alphabet, a-f. Check the task 6 for output examples).
def list_of_hexa_colors():
    result = []
    zero_to_nine = str(random.randint(0, 9))
    a_to_f = string.ascii_letters[:6]
    pool = zero_to_nine + a_to_f

    for _ in range(6):
        hexadecimal_colors = random.choice(pool)
        result.append(hexadecimal_colors)

    return '#' + ''.join(result)
print(list_of_hexa_colors())

# 2. Write a function list_of_rgb_colors which returns any number of RGB colors in an array.
def list_of_rgb_colors(RGB, num_of_rgb):
    result = []
    type_of_color = RGB
    red = random.randint(0, 255)
    green = random.randint(0, 255)
    blue = random.randint(0, 255)   
    iteration = 0 

    if type_of_color == 'rgb':
        while iteration < num_of_rgb:
            iteration += 1
            result.append(f'rgb({red}, {green}, {blue})')
        return result
    else:
        return 'You input value is wrong.'

print(list_of_rgb_colors('rgb', 2))

# 3. Write a function generate_colors which can generate any number of hexa or rgb colors.
def generate_colors(input_type_of_generated_color, num_of_generated_colors):
    result = []
    type_of_generated_color = input_type_of_generated_color
    red = random.randint(0, 255)
    green = random.randint(0, 255)
    blue = random.randint(0, 255)
    iteration = 0
    
    if type_of_generated_color == 'rgb':
        while iteration < num_of_generated_colors:
            iteration += 1
            result.append(f'rgb({red}, {green}, {blue})')
        return result
    elif type_of_generated_color == 'hexa':
        result = []
        basket = []
        zero_to_nine = str(random.randint(0, 9))
        a_to_f = string.ascii_letters[:6]
        pool = zero_to_nine + a_to_f

       
        for _ in range(6):
            hexadecimal_colors = random.choice(pool)
            basket.append(hexadecimal_colors)

        hexa = '#' + ''.join(basket)

        while iteration < num_of_generated_colors:
            iteration += 1
            result.append(hexa)
        return result
    else:
        return 'You input value is wrong.'
print(generate_colors('hexa', 4))

# Exercise: Level 3
# 1. Call your function shuffle_list, it takes a list as a parameter and it returns a shuffled list.
def shuffle_list(lst_val):
    result = []
    
    while len(result) != len(lst_val):
        rand_value_in_list = lst_val[random.randint(0, len(lst_val) - 1)]
        if rand_value_in_list not in result:
            result.append(rand_value_in_list)
    return result

print(shuffle_list(['Arvin', 3.14, True, False, 'Python']))

# 2. Write a function which returns an array of seven random numbers in a range of 0-9. All the numbers must be unique.
def array_of_seven_random_numbers():
    result = []

    while len(result) < 7:
        new_number = random.randint(0, 9)
        if new_number not in result:
            result.append(new_number)
    return result

print(array_of_seven_random_numbers())
