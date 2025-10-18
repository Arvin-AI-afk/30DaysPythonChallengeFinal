# Day 13: 30 Days Of Python Programming

# 1. Filter only negative and zero in the list using list comprehension.
print('ONLY NEGATIVE AND ZERP IN THE LIST')
numbers = [-4, -3, -2, -1, 0, 2, 4, 6]
negative_zero = [i for i in numbers if i <= 0]
print(negative_zero)
print('')

# 2. Flatten the following list of lists of lists to a one dimensional list:
print('FLATTEN THE LIST OF LISTS OF LISTS TO ONE DIMENSIONAL LIST')
list_of_lists =[[[1, 2, 3]], [[4, 5, 6]], [[7, 8, 9]]]
lst = [i for row in list_of_lists for number in row for i in number]
print(lst)
print('')

# 3. Using list comprehension create the following list of tuples:
print('LIST OF TUPLES')
list_of_tuples = [((i,i ** 0, i ** 1, i ** 2, i ** 3, i ** 4, i ** 5, i ** 6, i ** 7)) for i in range(11)]
print("[\n" + ",\n".join(str(t) for t in list_of_tuples) + "\n]")
print('')

# 4. Flatten the following list to a new list:
print('FLATTEN LIST TO A NEW LIST')
countries = [[('Finland', 'Helsinki')], [('Sweden', 'Stockholm')], [('Norway', 'Oslo')]]
upper_list_of_list = [[country.upper(), country[:3].upper(), capital.upper()]for sublist in countries for (country, capital) in sublist]
print(upper_list_of_list)
print('')

# 5. Change the following list to a list of dictionaries:
countries = [[('Finland', 'Helsinki')], [('Sweden', 'Stockholm')], [('Norway', 'Oslo')]]
dic_countries = [{'country':country.upper(), 'city': city.upper()} for sublist in countries for (country, city) in sublist]
print(dic_countries)
print('')

# 6. Change the following list of lists to a list of concatenated strings:
names = [[('Asabeneh', 'Yetayeh')], [('David', 'Smith')], [('Donald', 'Trump')], [('Bill', 'Gates')]]
full_name = [name +' '+ surname for lst_of_lst_of_tup in names for (name, surname) in lst_of_lst_of_tup]
print(full_name)

['Asabeneh Yetaeyeh', 'David Smith', 'Donald Trump', 'Bill Gates']
print('')

# 7. Write a lambda function which can solve a slope or y-intercept of linear functions.
print('Lambda Function Which Can Solve A Slope or Y-intercept Of Linear Functions')
slope = lambda x1, y1, x2, y2: (y2-y1) / (x2 - x1)
y_intercept = lambda x1, y1, x2, y2: y1 - slope(x1, y1, x2, y2) * x1
print(f'Slope: {slope(1, 5, 3, 9)}')
print(f'Y-intercept: {y_intercept(1, 5, 3, 9)}')

