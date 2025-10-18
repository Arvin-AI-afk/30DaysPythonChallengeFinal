# Exercises: Day 18

# Exercises: Level 1
# 1. What is the most frequent word in the following paragraph?
import re

print('FINDING THE MOST FREQUENT WORD IN A PARAGRAPH USING REGEX')
paragraph = 'I love teaching. If you do not love teaching what else can you love. I love Python if you do not love something which can give you all the capabilities to develop an application what else can you love.'

# Normalize words (remove punctuation + lowercase)
words = re.findall(r'\b\w+\b', paragraph)

result = []
checker = []

for word in words:
    if word not in checker:  # only process unique words
        checker.append(word)
        matches = re.findall(rf'\b{word}\b', paragraph)
        number_of_word = len(matches)
        result.append((number_of_word, word))

print(sorted(result, reverse=True))
print('')

# 2. The position of some particles on the horizontal x-axis are -12, -4, -3 and -1 in the negative direction, 0 at origin, 4 and 8 in the positive direction. Extract these numbers from this whole text and find the distance between the two furthest particles.
print('EXTRACTIONG PARTICLE POSITIONS FROM TEXT AND FINDING THE FURTHEST DISTANCE USING REGEX')
text = 'The position of some particles on the horizontal x-axis are -12, -4, -3 and -1 in the negative direction, 0 at origin, 4 and 8 in the positive direction. Extract these numbers from this whole text and find the distance between the two furthest particles.'

str_points = re.findall(r'-?\d+', text)
converted_points = []

for points_str_to_int in str_points:
    points = int(points_str_to_int)
    converted_points.append(points)

sorted_points = sorted(converted_points)
distance = sorted_points[-1] - sorted_points[0]
print(f'points = {str_points}\nsorted_points = {sorted_points}\ndistance = {sorted_points[-1]} - ({sorted_points[0]})\ndistance = {distance}')
print('')

# Exercises: Level 2
# 1. Write a pattern which identifies if a string is a valid python variable
print('CHECKING IF A STRING IS A VALID PYTHON VARIABLE NAME USING REGEX')
def is_valid_variable(var_name):
    # Check for empty string
    if not var_name:
        return f"'{var_name}' is not a valid python name variable."
    
    special_char_detector = re.findall(r'[^A-Za-z0-9_]', var_name)
    first_char_number_detector = bool(re.match(r'[0-9]', var_name))

    if not special_char_detector and first_char_number_detector != True:
        return f'{var_name} is a valid python name variable.'
    else:
        return f'{var_name} is not a valid python name variable.'

print(is_valid_variable(''))
print('')

# Exercises: Level 3
# 1. Clean the following text. After cleaning, count three most frequent words in the string.
print('CLEANING TEXT AND FINDING THE THREE MOST FREQUENT WORDS USING REGEX')
sentence = '''%I $am@% a %tea@cher%, &and& I lo%#ve %tea@ching%;. There $is nothing; &as& mo@re rewarding as educa@ting &and& @emp%o@wering peo@ple. ;I found tea@ching m%o@re interesting tha@n any other %jo@bs. %Do@es thi%s mo@tivate yo@u to be a tea@cher!?'''

def clean_text(sentence):
    clean_sentence = re.sub(r'[^a-zA-Z0-9\s]', '', sentence)
    return clean_sentence

def most_frequent_words(clean_sentence):
    words = re.findall(r'\b\w+\b', clean_sentence)

    result = []
    checker = []

    for word in words:
        if word not in checker: # only process unique words
            checker.append(word)
            matches = re.findall(rf'\b{word}\b', clean_sentence)
            number_of_word = len(matches)
            result.append((number_of_word, word))

    frequent_to_less_frequent = sorted(result, reverse = True)
    three_most_frequent_word = frequent_to_less_frequent[:3]
    return three_most_frequent_word

cleaned_text = clean_text(sentence) 
print(clean_text(sentence))
print(most_frequent_words(cleaned_text))
print('')