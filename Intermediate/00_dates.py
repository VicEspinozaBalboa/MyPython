# Dates
# import datetime
from datetime import datetime
now = datetime.now()

def print_date(date):
    print(date.year)
    print(date.month)
    print(date.day)
    print(date.hour)
    print(date.minute)
    print(date.second)
    print(date.timestamp())

print_date(now)

year_2027 = datetime(2027,1,1)
print_date (year_2027)

from datetime import time

current_time = time(21,6,0)

print(current_time.hour)
print(current_time.minute)
print(current_time.second)

from datetime import date
current_date = date.today()
print(current_date.year)
print(current_date.month)
print(current_date.day)

current_date = date(2026,7,4)

print(current_date.year)
print(current_date.month)
print(current_date.day)

from datetime import timedelta
time_delta = timedelta()




