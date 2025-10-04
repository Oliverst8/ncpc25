def convert(day):
    m = {"Mon": 0, "Tue": 1, "Wed" : 2, "Thu" : 3, "Fri": 4, "Sat" : 5, "Sun" : 6 }
    d = m[day[0]]
    h, m = map(int, day[1].split(":"))
    total = d * 24*60 + h * 60 + m
    return total

def pretty(time):
    day = time//(24*60)
    time -= day * 24*60
    hour = time//60
    time -= hour * 60
    min = time
    count = 0
    hasDay = day > 0
    if hasDay:
        count += 1
    hasHour = hour > 0
    if hasHour:
        count += 1
    hasMin = min > 0
    if hasMin:
        count += 1
    splitOp = ""
    if count == 3:
        splitOp = ", "
    elif count == 2:
        splitOp = " and "
    else:
        splitOp = ""
    s = ""
    if hasDay:
        d = "days" if day > 1 else "day"
        s += f"{day} {d}{splitOp}"
        count -= 1
    if hasHour:
        h = "hours" if hour > 1 else "hour"
        s += f"{hour} {h}" 
        if count > 1:
            s += splitOp
    if hasMin:
        m = "minutes" if min > 1 else "minute"
        s += f"{min} {m}"
    return s


day1 = input().split()
day2 = input().split()

day1 = convert(day1)
day2 = convert(day2)

if day1 > day2:
    max = convert(["Sun", "24:00"])
    time = max - day1 + day2
    print(pretty(time))
elif day1 == day2:
    print("7 days")
else:
    time = day2 - day1
    print(pretty(time))

