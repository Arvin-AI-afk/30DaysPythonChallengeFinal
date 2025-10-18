# Day 19: 30 Days Of Python Programming

# Exercises: Level 1

# 1. Write a function which count number of lines and number of words in a text. All the files are in the data the folder: 
# a) Read obama_speech.txt file and count number of lines and words.
print('OBAMA SPEECH')
def read_file(filepath):
    with open(filepath, encoding="utf-8") as f:
        text = f.read()
    lines = text.splitlines()
    return text, lines

def count_number_of_lines(lines):
    return len(lines)

def count_number_of_words(text):
    return len(text.split())

filepath = 'C:/Users/Arvin/Documents/IT Practice & Projects/Python/30DaysOfPython/data/obama_speech.txt'

text, lines = read_file(filepath)

print("Number of lines:", count_number_of_lines(lines))
print("Number of words:", count_number_of_words(text))
print('')

# b) Read michelle_obama_speech.txt file and count number of lines and words.
print('MICHELLE OBAMA SPEECH')
def read_file(filepath):
    with open(filepath, encoding='utf-8') as f:
        text = f.read()
    lines = text.splitlines()
    return text, lines

def count_number_of_lines(lines):
    return len(lines)

def count_number_of_words(text):
    return len(text.split())

filepath = 'C:/Users/Arvin/Documents/IT Practice & Projects/Python/30DaysOfPython/data/michelle_obama_speech.txt'

text, lines = read_file(filepath)

print("Number of lines:", count_number_of_lines(lines))
print("Number of words:", count_number_of_words(text))
print('')
# c) Read donald_speech.txt file and count number of lines and words.
print('DONALD SPEECH')
def read_file(filepath):
    with open(filepath, encoding='utf-8') as f:
        text = f.read()
    lines = text.splitlines()
    return text, lines

def count_number_of_lines(lines):
    return len(lines)

def count_number_of_words(text):
    return len(text.split())

filepath = 'C:/Users/Arvin/Documents/IT Practice & Projects/Python/30DaysOfPython/data/donald_speech.txt'

text, lines = read_file(filepath)

print("Number of lines:", count_number_of_lines(lines))
print("Number of words:", count_number_of_words(text))
print('')

# d) Read melina_trump_speech.txt file and count number of lines and words.
print('MELINA TRUMP SPEECH')
def read_file(filepath):
    with open(filepath, encoding='utf-8') as f:
        text = f.read()
    lines = text.splitlines()
    return text, lines

def count_number_of_lines(lines):
    return len(lines)

def count_number_of_words(text):
    return len(text.split())

filepath = 'C:/Users/Arvin/Documents/IT Practice & Projects/Python/30DaysOfPython/data/melina_trump_speech.txt'

text, lines = read_file(filepath)

print("Number of lines:", count_number_of_lines(lines))
print("Number of words:", count_number_of_words(text))
print('')

# 2. Read the countries_ data.json data file in data directory, create a function that finds the ten most spoken languages.
import json

def most_spoken_languages(filename, length):
    with open(filename, 'r', encoding='utf-8') as file:
        countries_data = json.load(file)

    languages_list = []
    for country in countries_data:
        for language in country.get("languages", []):
            languages_list.append(language)

    language_count = {}
    for lang in languages_list:
        language_count[lang] = language_count.get(lang, 0) + 1

    sorted_languages = sorted(language_count.items(), key=lambda x: x[1], reverse=True)
    result = [(count, lang) for lang, count in sorted_languages[:length]]

    # Build formatted output string instead of printing directly
    output = "[\n"
    for count, lang in result:
        output += f" ({count}, '{lang}'),\n"
    output += "]"
    return output

print(most_spoken_languages(filename='./data/countries_data.json', length=10))
# 3. Read the countries_data.json data file in data directory, create a function that creates a list of the ten most populated countries.

# 4. Extract all incoming email addresses as a list from the email_exchange_big.txt file.

# 5. Find the most common words in the English language. Call the name of your function find_most_common_words, it will take two parameters - a string or a file and a positive integer, indicating the number of words. Your function will return an array of tuples in descending order. Check the output.

# 6. Use the function, find_most_frequent_words to find: a) The ten most frequent words used in Obama's speech b) The ten most frequent words used in Michelle's speech c) The ten most frequent words used in Trump's speech d) The ten most frequent words used in Melina's speech.

# 7. Write a python application that checks similarity between two texts. It takes a file or a string as a parameter and it will evaluate the similarity of the two texts. For instance check the similarity between the transcripts of Michelle's and Melina's speech. You may need a couple of functions, function to clean the text(clean_text), function to remove support words(remove_support_words) and finally to check the similarity(check_text_similarity). List of stop words are in the data directory.

# 8. Find the 10 most repeated words in the romeo_and_juliet.txt

# 9. Read the hacker news csv file and find out: a) Count the number of lines containing python or Python b) Count the number lines containing JavaScript, javascript or Javascript c) Count the number lines containing Java and not JavaScript.