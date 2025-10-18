# Day 16: 30 Days Of Python Programming

# 1. Get the current day, month, year, hour, minute and timestamp from datetime module
from datetime import datetime

print('CURRENT DAY, MONTH, YEAR, HOUR, MINUTE AND TIMESTAMP')
now = datetime.now()
day = now.day
month = now.month
year = now.year
hour = now.hour
minute = now.minute
timestamp = now.timestamp()
print(f'Day = {day}, Month = {month}, Year = {year}, Hour = {hour}, Minute = {minute}, Timestamp = {timestamp}')
print('')

# 2. Format the current date using this format: "%m/%d/%Y, %H:%M:%S"
from datetime import datetime

print('CURRENT DATE FORMAT USING "%m/%d/%Y, %H:%M:%S"')
now = datetime.now()
current_datetime = now.strftime("%m/%d/%Y, %H:%M:%S")
print(f'Current datetime: {current_datetime}')
print('')

# 3. Today is 5 December, 2019. Change this time string to time.
from datetime import datetime

print('TIME STRING TO TIME')
today_str = '5 December, 2019'
str_to_time = datetime.strptime(today_str, "%d %B, %Y")
print(f"Date object: {str_to_time}")
print('')

# 4. Calculate the time difference between now and new year.
from datetime import datetime

print('TIME DIFFERENCE BETWEEN NOW AND NEW YEAR')
now = datetime.now()
today = datetime(year = now.year, month = now.month, day = now.day, hour = now.hour, minute = now.minute, second = now.second)
new_year = datetime(year = 2026, month = 1, day = 1, hour = 0, minute = 0, second = 0)
diff = new_year - now
print('Time left for new year: ', diff)
print('')

# 5. Calculate the time difference between 1 January 1970 and now.
from datetime import datetime

print('THE DIFFERENCE BETWEEN 1 JANUARY 1970 AND NOW')
now = datetime.now()
today = datetime(year = now.year, month = now.month, day = now.day, hour = now.hour, minute = now.minute, second = now.second)
before = datetime(year = 1970, month = 1, day = 1, hour = 0, minute = 0, second = 0)
diff = now - before
print('Time difference 1970 and now: ', diff)

# 6. Think, what can you use the datetime module for? Examples:
# i.   Time series analysis
# ii.  To get a timestamp of any activities in an application
# iii. Adding posts on a blog