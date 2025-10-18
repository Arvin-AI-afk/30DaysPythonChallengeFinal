# Day 8: 30 Days Of Python Programming

# Exercises: Level 1
# 1. Create an empty dictionary called dog
dog = {}                                                # empty dict {}
dog = dict()                                            # empty dict {}

# 2. Add name, color, breed, legs, age to the dog dictionary
dog = {
    'name':'Chubby',
    'color':'white & brown',
    'breed':'aspin',
    'legs':4,
    'age': 1
}                                                       # Output {'name': 'Chubby', 'color': 'white & brown', 'breed': 'aspin', 'legs': 4, 'age': 1}

# 3. Create a student dictionary and add first_name, last_name, gender, age, marital status, skills, country, city and address as keys for the dictionary
student = {
    'first_name':'Arvin',
    'last_name':'Paguio',
    'gender':'Male',
    'age':24,
    'marital_status':'Single',
    'skills':['Python','CAD','C++','Embeded System'],
    'country':'Philippines',
    'city':'Lucena City',
    'address':{
        'street':'101 Ml. Tagarao St.',
        'zipcode':'4301'
    }
}
# 4. Get the length of the student dictionary
len(student)                                            # Output 9

# 5. Get the value of skills and check the data type, it should be a list
type(student['skills'])                                 # Output <class 'list'>

# 6. Modify the skills values by adding one or two skills
student['skills'].append('HTML')                        # Adding in a key skills with an item 'HTML'
student['skills'].append('CSS')                         # Adding in a key skills with a item 'CSS'

# 7. Get the dictionary keys as a list
student.keys()                                          # dict_keys(['first_name', 'last_name', 'gender', 'age', 'marital_status', 'skills', 'country', 'city', 'address'])

# 8. Get the dictionary values as a list
student.values()                                        # dict_values(['Arvin', 'Paguio', 'Male', 24, 'Single', ['Python', 'CAD', 'C++', 'Embeded System', 'HTML', 'CSS'], 'Philippines', 'Lucena City', {'street': '101 Ml. Tagarao St.', 'zipcode': '4301'}])

# 9. Change the dictionary to a list of tuples using items() method
student.items()                                         # dict_items([('first_name', 'Arvin'), ('last_name', 'Paguio'), ('gender', 'Male'), ('age', 24), ('marital_status', 'Single'), ('skills', ['Python', 'CAD', 'C++', 'Embeded System', 'HTML', 'CSS']), ('country', 'Philippines'), ('city', 'Lucena City'), ('address', {'street': '101 Ml. Tagarao St.', 'zipcode': '4301'})])

# 10. Delete one of the items in the dictionary
student.pop('first_name')                               # removes the first_name item

# 11. Delete one of the dictionaries
del student                                             # ERROR