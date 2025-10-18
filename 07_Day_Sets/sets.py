# Day 7: 30 Days Of Python Programming

# sets
it_companies = {'Facebook','Google','Microsoft','Apple','IBM','Oracle','Amazon'}
A = {19,22,24,20,25,26}
B = {19,22,20,25,26,24,28,27}
ages = [22,19,24,25,26,24,25,24]

# Exercise: Level 1

# 1. Find the length of the set it_companies
len(it_companies)                                                            # Outut 7

# 2. Add 'Twitter' to it_companies
it_companies.add('Twitter')                                                  # Output {'Microsoft', 'Facebook', 'Oracle', 'Apple', 'IBM', 'Google', 'Amazon', 'Twitter'}

# 3. Insert multiple IT companies at once to the set it_companies
it_companies.update(['Erricson','Accer','Asus'])                             # Output {'Asus', 'Twitter', 'Oracle', 'Accer', 'Google', 'Apple', 'Microsoft', 'Erricson', 'Amazon', 'Facebook', 'IBM'}

# 4. Remove one of the companies from the set it_companies
it_companies.remove('Asus')

# 5. What is the difference between remove and discard
# We can remove an item from a set using remove() method. If the item is not found remove() method will raise errors, so it is good to check if the item exist in the given set. However, discard() method doesn't raise any errors

# Exercise: Level 2

# 1. Join A and B
A.union(B)                                                                   # Output {19, 20, 22, 24, 25, 26, 27, 28}

# 2. Find A intersection B
A.intersection(B)                                                            # Output {19, 20, 22, 24, 25, 26}

# 3. Is A subset of B
A.issubset(B)                                                                # True

# 4. Are A and B disjoint sets
A.isdisjoint(B)                                                              # False

# 5. Join A with B and B with A
C = A.union(B)
D = B.union(A)
C.update(D)                                                                  # Output {19, 20, 22, 24, 25, 26, 27, 28}
C.union(D)                                                                   # Output {19, 20, 22, 24, 25, 26, 27, 28}

# 6. What is the symmetric difference between A and B
A.symmetric_difference(B)                                                    # Output {27, 28}

# 7. Delete the sets completely
del it_companies                                                             # Error
del A                                                                        # Error
del B                                                                        # Error

# Exercise: Level 3

# 1. Convert the ages to a set and compare the length of the list and the set, which one is bigger?
lst = len(ages)                                                              # length of the list 8
ages = set(ages)
st = len(ages)                                                               # length of the set  5

print('List is bigger than set:', lst > st)                                  # It means list is bigger than set, because set 1 count only if the value is repeatable

# 2. Explain the difference between the following data types: string, list, tuple and set
# String is a text under single quote, double quote, or tripple quote 
# List it is ordered and mutable
# Tuple it is ordered and imutable
# Set unordered and un-indexed

# 3. I am a teacher and I love to inspire and teach people. How many unique words have been used in the sentence? Use the split methods and set to get the unique words
txt = 'I am a teacher and I love to inspire and teach people'
txt.split()                                                                 # To split each word
Set = set(txt)                                                              # To convert string into set
len(Set)                                                                    # Output 17 unique words