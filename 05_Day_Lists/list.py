# Day 5: 30 Days Of Python Programming

# Exercise: Level 1

# 1. Declare an empty list
empty_list = []                                                                 # Output []

# 2. Declare a list with more than 5 items
five_item_list = ['item1', 'item2', 'item3', 'item4', 'item5']                  # Output ['item1', 'item2', 'item3', 'item4', 'item5']    

# 3. Find the length of your list
print('LENGTH OF A LIST')
print(len(empty_list))                                                          # Output 0
print(len(five_item_list))                                                      # Output 5
print('')

# 4. Get the first item, the middle item and the last item of the list
print('LIST OF ITEM FIRST, MIDDLE, AND LAST')
middle_item = (len(five_item_list) // 2)
print('first item:', five_item_list[0])                                         # Output item1
print('middle item:', five_item_list[middle_item])                              # Output item3
print('last item:', five_item_list[-1])                                         # Output item5
print('')

# 5. Declare a list called mixed_data_types, put your(name, age, height, marital status, address)
mix_data_types = ['name', 'age', 'height', 'marital status', 'address']

# 6. Declare a list variable named it_companies and assign initial values Facebook, Google, Microsoft, Apple, IBM, Oracle and Amazon
it_companies = ['Facebook', 'Google','Microsoft', 'Apple', 'IBM', 'Oracle', 'Amazon']

# 7. Print the list using print()
print('MIX DATA TYPES PRINT INDEX VALUE, MODIFY, & INSERT')
print(mix_data_types)                                                          # Output ['name', 'age', 'height', 'marital status', 'address']
print(it_companies)                                                            # Output ['Facebook', 'Google','Microsoft', 'Apple', 'IBM', 'Oracle', 'Amazon']

# 8. Print the number of companies in the list
print('Number of companies in the list:',len(it_companies))                    # Output 7

# 9. Print the first, middle and last company
it_companies = ['Facebook', 'Google','Microsoft', 'Apple', 'IBM', 'Oracle', 'Amazon']
middle_it_companies = len(it_companies) // 2
print('First company:',it_companies[0])                                        # Output Facebook
print('Middle company:',it_companies[middle_it_companies])                     # Output Apple
print('Last company:',it_companies[-1])                                        # Output Amazon
print('')

# 10. Print the list after modifying one of the companies
print('DATA TYPES MODIFY, ADD, & INSERT')
it_companies[0] = 'Instagram'
print(it_companies)                                                            # Output ['Instagram', 'Google','Microsoft', 'Apple', 'IBM', 'Oracle', 'Amazon']

# 11. Add an IT company to it_companies
it_companies.insert(0,'IT company')
print(it_companies)                                                            # Output ['IT company', 'Instagram', 'Google', 'Microsoft', 'Apple', 'IBM', 'Oracle', 'Amazon']

# 12. Insert an IT company in the middle of the companies list
it_companies.insert(4,'IT company')
print(it_companies)

# 13. Change one of the it_companies names to uppercase (IBM excluded!)
it_companies[1] = 'INSTAGRAM'
print(it_companies)
print('')

# 14. Join the it_companies with a string '#;  '
print('MIX DATA TYPES JOINING, CHECKING, SORT, & REVERSE')
string = '#;  '
it_companies.extend(string)
print(it_companies)

# 15. Check if a certain company exists in the it_companies list
does_exist = 'Google' in it_companies
doesnt_exist = 'Banana' in it_companies
print('Does Google in IT companies:',does_exist)
print('Does Banana in IT companies:',doesnt_exist)

# 16. Sort the list using sort() method
it_companies = ['Facebook', 'Google','Microsoft', 'Apple', 'IBM', 'Oracle', 'Amazon']
it_companies.sort()
print(it_companies)

# 17. Reverse the list in descending order using reverse() method
it_companies = ['Facebook', 'Google','Microsoft', 'Apple', 'IBM', 'Oracle', 'Amazon']
it_companies.sort(reverse = True)
print(it_companies)
print('')

# 18. Slice out the first 3 companies from the list
print('DATA TYPES SLICE, REMOVE, & DEL')
it_companies = ['Facebook', 'Google','Microsoft', 'Apple', 'IBM', 'Oracle', 'Amazon']
first_three_companies = it_companies[0:3]
print('First three companies:',first_three_companies)

# 19. Slice out the last 3 companies from the list
it_companies = ['Facebook', 'Google','Microsoft', 'Apple', 'IBM', 'Oracle', 'Amazon']
last_three_companies = it_companies[-4:-1]
print('Last three companies:',last_three_companies)    

# 20. Slice out the middle IT company or companies from the list
it_companies = ['Facebook', 'Google','Microsoft', 'Apple', 'IBM', 'Oracle', 'Amazon']
middle_company = it_companies[3]
print('Slice out the middle IT company list:',middle_company)  

# 21. Remove the first IT company from the list
it_companies = ['Facebook', 'Google','Microsoft', 'Apple', 'IBM', 'Oracle', 'Amazon']
it_companies.remove('Facebook')
print('Remove the first IT company list:',it_companies)

# 22. Remove the middle IT company or companies from the list
it_companies = ['Facebook', 'Google','Microsoft', 'Apple', 'IBM', 'Oracle', 'Amazon']
it_companies.pop(3)
print('Remove the middle IT company list:',it_companies)

# 23. Remove the last IT company from the list
it_companies = ['Facebook', 'Google','Microsoft', 'Apple', 'IBM', 'Oracle', 'Amazon']
del it_companies[-1]
print('Remove the last IT company list:',it_companies)

# 24. Remove all IT companies from the list
it_companies = ['Facebook', 'Google','Microsoft', 'Apple', 'IBM', 'Oracle', 'Amazon']
it_companies.clear()
print('Remove all IT companies list:',it_companies)

# 25. Destroy the IT companies list
it_companies = ['Facebook', 'Google','Microsoft', 'Apple', 'IBM', 'Oracle', 'Amazon']
del it_companies
print('')

# 26. Join the following lists: front_end = ['HTML', 'CSS', 'JS', 'React', 'Redux'] back_end = ['Node','Express', 'MongoDB']
print('DATA TYPES EXTEND, COPY, & INSERT')
front_end = ['HTML', 'CSS', 'JS', 'React', 'Redux']
back_end = ['Node','Express', 'MongoDB']

front_end.extend(back_end)
print(front_end)

# 27. After joining the lists in question 26. Copy the joined list and assign it to a variable full_stack. Then insert Python and SQL after Redux
full_stack = front_end.copy()
full_stack.insert(5,'Python')
full_stack.insert(6,'SQL')
print(full_stack)
print('')

# Exercise: Level 2

# 1. The following is a list of 10 students ages:
ages = [19, 22, 19, 24, 20, 25, 26, 24, 25, 24]
print('LIST OF STUDENTS AGES')

# i. Sort the list and find the min and max age
ages.sort()
print(ages, '\nMin.:',ages[0], '\nMax.:',ages[-1])                                  # Output Min 19 & Max 26

# ii. Add the min age and the max age again to the list
ages.append(26)
ages.append(19)
print('Add the min age and the max age again to the list',ages)

# iii. Find the median age (one middle item or two middle items divided by two)
ages = [19, 22, 19, 24, 20, 25, 26, 24, 25, 24]
ages.sort()
print('Median age:', int((int(ages[4]) + int(ages[5])) / 2))

# iv. Find the average age (sum of all items divided by their number)
average_age = sum(ages) / len(ages)
print('Average age:', average_age)

# Find the range of the ages (max minus min)
print('Range of the ages:',ages[-1]-ages[0])

# Compare the value of (min - average) and (max - average), use abs() method
print('Min - average:',abs(ages[0]- average_age),'\nMax - average:',abs(ages[-1] - average_age))
print('')

# Find the middle country(ies) in the countries list
print('LIST OF COUNTRIES')
import countries
middle_country = countries.countries[len(countries.countries) // 2]                         # Total number of countries divide 2 to get the middle country
print('The middle country(ies) in the countries list:', middle_country)                     # Output Lesotho

# Divide the countries list into two equal lists if it is even if not one more country for the first half
print('First half countries:\n', countries.countries[0:97])
print('Second half countries:\n', countries.countries[97:])

# ['China', 'Russia', 'USA', 'Finland', 'Sweden', 'Norway', 'Denmark']. Unpack the first three countries and the rest as scandic countries
countries = ['China', 'Russia', 'USA', 'Finland', 'Sweden', 'Norway', 'Denmark']
first_country, second_country, third_country, *scandic = countries
print('First country:', first_country)                                                      # Output China
print('Second country:', second_country)                                                    # Output Russia
print('Third country:', third_country)                                                      # Output USA
print('Scandic countries:', *scandic)                                                       # Output Finland Sweden Norway Denmark