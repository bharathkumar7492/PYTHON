import datetime

date = datetime.date(2025, 2, 1)
print(date)

today = datetime.date.today()
print(f"Today date is {today}")


print("--------------------")


time = datetime.time(12, 30, 0)
print(time)

now = datetime.datetime.now()
print(f"Current time is {now}")

print("--------------------------")

now = now.strftime("%H:%M:%S %m %d %y")                         # %H %M %s - this is format specifier
print(now)

print("-------------------------")




target_datetime = datetime.datetime(2030,2,1, 12,20,1)
current_datetime = datetime.datetime.now()

if target_datetime < current_datetime:
    print("target time has passed")
else:
    print("target time has not passed")
