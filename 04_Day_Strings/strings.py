# Day 4: 30 Days Of Python Programming

# 1. Concatenate the string 'Thirty', 'Days', 'Of', 'Python' to a single string, 'Thirty Days Of Python'
print('CONCATENATION')
print('Thirty' +' '+ 'Days' +' '+ 'Of' +' '+ 'Python')

# 2. Concatenate the string 'Coding', 'For' , 'All' to a single string, 'Coding For All'
print('Coding' +' '+ 'For' +' '+ 'All')
print('')

# 3. Declare a variable named company and assign it to an initial value "Coding For All"
print('DIFFERENT METHODS TO FORMAT STRING')
company = 'Coding For All'

# 4. Print the variable company using print()
print('String:', company)

# 5. Print the length of the company string using len() method and print()
print('Len:', len(company))

# 6. Change all the characters to uppercase letters using upper() method
print('Upper:', company.upper())

# 7. Change all the characters to lowercase letters using lower() method
print('Lower:', company.lower())

# 8. Use capitalize(), title(), swapcase() methods to format the value of the string Coding For All
print('Capitalize:', company.capitalize())
print('Tittle:', company.title())
print('Swapcase:', company.swapcase())

# 9. Cut(slice) out the first word of Coding For All string
print('Slice:', company[7:])

# 10. Check if Coding For All string contains a word Coding using the method index, find or other methods
print('Find:', company.find('Coding'))
print('')

# 11. Replace the word coding in the string 'Coding For All' to Python
print('Replace:',company.replace('Coding','Python'))

# 12. Change Coding for All to Python for Everyone using the replace method or other methods
print('Replace:', company.replace('Coding For All', 'Python For Everyone'))

# 13. Split the string 'Coding For All' using space as the separator (split())
print('Split:', company.split())

# 14. "Facebook, Google, Microsoft, Apple, IBM, Oracle, Amazon" split the string at the comma
websites = 'Facebook, Google, Microsoft, Apple, IBM, Oracle, Amazon'
print('Split:',websites.split(', '))

# 15. What is the character at index 0 in the string Coding For All
print('Index 0:', company[0])
print('')

# 16. What is the last index of the string Coding For All
print('Last Index:', company[-1])

# 17. What character is at index 10 in "Coding For All" string
print('Index 10:', company[10])

# 18. Create an acronym or an abbreviation for the name 'Python For Everyone'
message = 'Python For Everyone'
print('Acronym:', message[0], message[7], message[11])

# 19. Create an acronym or an abbreviation for the name 'Coding For All'
message_1 = 'Coding For All'
print('Acronym:', message_1[0], message_1[7], message_1[11])

# 20. Use index to determine the position of the first occurrence of C in Coding For All
print('Position Of C:', company.index('C'))

# 21. Use index to determine the position of the first occurrence of F in Coding For All
print('Position Of F:', company.index('F'))

# 22. Use rfind to determine the position of the last occurrence of l in Coding For All People
text = 'Coding For All People'
print('Position Of l:', text.rfind('l'))
print('')

# 23. Use index or find to find the position of the first occurrence of the word 'because' in the following sentence: 'You cannot end a sentence with because because because is a conjunction'
phrase = 'You cannot end a sentence with because because because is a conjunction'
print('Find "because" position:', phrase.index('because'))

# 24. Use rindex to find the position of the last occurrence of the word because in the following sentence: 'You cannot end a sentence with because because because is a conjunction'
print('Find last "because" position:', phrase.rindex('because'))

# 25. Slice out the phrase 'because because because' in the following sentence: 'You cannot end a sentence with because because because is a conjunction'
print('Slice because because because:', phrase.replace('because because because',''))
print('')

# 26. Does "Coding For All" start with a substring Coding?
print('Does "Coding For All" start with a substring Coding?', company.startswith('Coding'))

# 27. Does 'Coding For All' end with a substring coding?
print('Does "Coding For All" end with a substring Coding?', company.endswith('coding'))
print('')

# 28. '   Coding For All      '  , remove the left and right trailing spaces in the given string
spaces = '   Coding For All      '
print('Left & right spaces:', spaces.strip())

# 29. Which one of the following variables return True when we use the method isidentifier(): 30DaysOfPython or thirty_days_of_python
sample_1 = '30DaysOfPython'
sample_2 = 'thirty_days_of_python'

print('isidentifier():','30DaysOfPython-',sample_1.isidentifier(),'thirty_days_of_python-',sample_2.isidentifier())

# 30. The following list contains the names of some of python libraries: ['Django', 'Flask', 'Bottle', 'Pyramid', 'Falcon']. Join the list with a hash with space string.
libraries = ['Django', 'Flask', 'Bottle', 'Pyramid', 'Falcon']
result = '# '.join(libraries)
print('Libraries:', result)
print('')

# 31. Use the new line escape sequence to separate the following sentences
print('New line escape:','\nI am enjoying this challenge. \nI just wonder what is next.')
print('')

# 32. Use a tab escape sequence to write the following lines
print('Tab escape:')
print('Name\tAge\tCountry\t\tCity')
print('Arvin\t25\tPhilippines\tLucena')
print('')

# 33. Use the string formatting method to display the following
radius = 10
area = 3.14 * radius ** 2
formated_string = 'The area of a circle with radius {} is {:.0f} meters square.'.format(radius,area)
print('String formating new style string formatting (str.format):')
print(formated_string)
print('')

# 34. Make the following using string formatting methods
a = 8
b = 6
print('String formating interpolation / f-strings:')
print(f'{a} + {b} = {a+b}')
print(f'{a} - {b} = {a-b}')
print(f'{a} * {b} = {a*b}')
print(f'{a} / {b} = {a/b:.2f}')
print(f'{a} % {b} = {a%b}')
print(f'{a} // {b} = {a//b}')
print(f'{a} ** {b} = {a**b}')
