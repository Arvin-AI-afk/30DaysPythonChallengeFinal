# Day 20: 30 Days Of Python Programming

# 1. Read this url and find the 10 most frequent words. romeo_and_juliet = 'http://www.gutenberg.org/files/1112/1112.txt'
import requests
import re

url = 'https://www.gutenberg.org/files/1112/1112-0.txt'
response = requests.get(url)

romeo_and_juliet = response.text    

words = re.findall(r'\b\w+\b', romeo_and_juliet)

result = []
checker = []

for word in words:
    if word not in checker:  # only process unique words
        checker.append(word)
        matches = re.findall(rf'\b{word}\b', romeo_and_juliet)
        number_of_word = len(matches)
        result.append((number_of_word, word))

order_most_frequent_words_to_least = sorted(result, reverse=True)
print(order_most_frequent_words_to_least[0:10])
print('')

# 2. Read the cats API and cats_api = 'https://api.thecatapi.com/v1/breeds' and find:
# i.   The min, max, mean, median, standard deviation of cats' weight in metric units.
# ii.  The min, max, mean, median, standard deviation of cats' lifespan in years.
# iii. Create a frequency table of country and breed of cats

url = 'https://api.thecatapi.com/v1/breeds'
response = requests.get(url)
cats_api = response.json()
print(cats_api)