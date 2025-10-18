# Day 25: 30 Days Of Python Programming

# Exercises: Level 1

import pandas as pd

# 1. Read the hacker_news.csv file from data directory.
print('1. READ hacker_news.csv DATA')
df = pd.read_csv('hacker_news.csv')
print(df)
print('')

# 2. Get the first five rows.
print('IRST FIVE ROWS')
first_five_rows = df.head()
print(first_five_rows)
print('')

# 3. Get the last five rows.
print('LAST FIVE ROWS')
last_five_rows = df.tail()
print(last_five_rows)
print('')

# 4. Get the title column as pandas series.
print('TITLE COLUMN (AS SERIES)')
title = pd.Series(df['title'])
print(title)
print('')

# 5. Count the number of rows and columns.
print('5. NUMBER OF ROWS AND COLUMNS')
number_of_rows_and_columns = df.shape
print(number_of_rows_and_columns)
print('')

# 6. Filter the titles which contain python.
print('TITLES CONTAINING "python"')
titles_contain_python = df[df["title"].str.contains('python', case=False, na=False)]
print(titles_contain_python)
print('')

# 7. Filter the titles which contain JavaScript.
print('TITLES CONTAINING "JavaScript"')
titles_contain_javascript = df[df["title"].str.contains('JavaScript', case=False, na=False)]
print(titles_contain_javascript)
print('')

# 8. Explore the data and make sense of it.
if 'author' in df.columns:
    print('TOP 10 AUTHORS')
    print(df['author'].value_counts().head(10))