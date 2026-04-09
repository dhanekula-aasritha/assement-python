# 1)Given number of minutes, Convert minutes into human readable form:

minutes = int(input("Enter minutes: "))

hours = minutes // 60
remaining_minutes = minutes % 60

if hours > 0 and remaining_minutes > 0:
    print(f"{hours} hr {remaining_minutes} minutes")
elif hours > 0:
    print(f"{hours} hr")
else:
    print(f"{remaining_minutes} minutes")