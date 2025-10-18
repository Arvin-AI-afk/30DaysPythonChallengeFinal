# Day 17: 30 Days Of Python Programming

# 1. names = ['Finland', 'Sweden', 'Norway','Denmark','Iceland', 'Estonia','Russia']. Unpack the first five countries and store them in a variable nordic_countries, store Estonia and Russia in es, and ru respectively.
print('UNPACKING LIST OF COUNTRY')
names = ['Finland', 'Sweden', 'Norway','Denmark','Iceland', 'Estonia','Russia']
*nordic_countries, es, ru = names
print(f'Nordic countries: {nordic_countries}')
print(f'Estonia: {es}')
print(f'Russia: {ru}')