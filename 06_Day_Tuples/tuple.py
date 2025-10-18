# Exercises: Day 6

# Exercises: Level 1

# 1. Create an empty tuple
empty_tuple = tuple()                                                       # Output is ()

# 2. Create a tuple containing names of your sisters and your brothers (imaginary siblings are fine)
sisters = ('Colet', 'Maloi', 'Aiah', 'Mika', 'Stacey')                      # Output is ('Colet', 'Maloi', 'Aiah', 'Mika', 'Stacey') 
brothers = ('Goku', 'Naruto', 'Luffy', 'Ichhigo', 'Tanjiro')                # Output is ('Goku', 'Naruto', 'Luffy', 'Ichhigo', 'Tanjiro')

# 3. Join brothers and sisters tuples and assign it to siblings
siblings = sisters + brothers                                               # Output is ('Colet', 'Maloi', 'Aiah', 'Mika', 'Stacey', 'Goku', 'Naruto', 'Luffy', 'Ichhigo', 'Tanjiro')

# 4. How many siblings do you have?
number_of_siblings_I_have = len(siblings)                                   # Output is 10

# 5. Modify the siblings tuple and add the name of your father and mother and assign it to family_members
siblings = list(siblings)                                                   # Converting tuple into list because tuple is immutable
siblings.append('Boa Hancock')                                              # Output is ['Colet', 'Maloi', 'Aiah', 'Mika', 'Stacey', 'Goku', 'Naruto', 'Luffy', 'Ichhigo', 'Tanjiro', 'Boa Hancock']
siblings.append('Dragon')                                                   # Output is ['Colet', 'Maloi', 'Aiah', 'Mika', 'Stacey', 'Goku', 'Naruto', 'Luffy', 'Ichhigo', 'Tanjiro', 'Boa Hancock', 'Dragon']
family_members = tuple(siblings)                                            # Output is ('Colet', 'Maloi', 'Aiah', 'Mika', 'Stacey', 'Goku', 'Naruto', 'Luffy', 'Ichhigo', 'Tanjiro', 'Boa Hancock', 'Dragon')

# Exercise: Level 2

# 1. Unpack siblings and parents from family_members
siblings = family_members[0:10]                                             # Output is ('Colet', 'Maloi', 'Aiah', 'Mika', 'Stacey', 'Goku', 'Naruto', 'Luffy', 'Ichhigo', 'Tanjiro')
parents = family_members[-2:]                                               # Output is ('Boa Hancock', 'Dragon')

# 2. Create fruits, vegetables and animal products tuples. Join the three tuples and assign it to a variable called food_stuff_tp
fruits = ('banana','orange','mango','lemon')                                # Output is ('banana','orange','mango','lemon')
vegetables = ('cabbage', 'potato','carrot','onion','garlic')                # Output is ('cabbage', 'potato','carrot','onion','garlic')
animal_products = ('chicken','pork','beef','fish')                          # Output is ('chicken','pork','beef','fish')
food_stuff_tp = fruits + vegetables + animal_products                       # Output is ('banana','orange','mango','lemon','cabbage', 'potato','carrot','onion','garlic','chicken','pork','beef','fish')

# 3. Change the about food_stuff_tp tuple to a food_stuff_lt list
food_stuff_lt = list(food_stuff_tp)

# 4. Slice out the middle item or items from the food_stuff_tp tuple or food_stuff_lt list
middle_items = food_stuff_lt[5:7]                                           # Output is ['potato', 'carrot']

# 5. Slice out the first three items and the last three items from food_staff_lt list
del food_stuff_lt[0:3]                                                      # Output is ['lemon', 'cabbage', 'potato', 'onion', 'garlic', 'chicken', 'pork', 'beef', 'fish']
del food_stuff_lt[6:]                                                       # Output is ['lemon', 'cabbage', 'potato', 'onion', 'garlic', 'chicken']

# 6. Delete the food_staff_tp tuple completely
del food_stuff_tp                                                           # Output is NameError: name 'food_stuff_tp' is not defined

# 7. Check if an item exists in tuple:
nordic_countries = ('Denmark', 'Finland','Iceland', 'Norway', 'Sweden')

# i. Check if 'Estonia' is a nordic country
'Estonia' in nordic_countries                                               # Output is False

# ii. Check if 'Iceland' is a nordic country
'Iceland' in nordic_countries                                               # Output is True