def damage(dmg, speed, time):
    # Python is using "or"
    if dmg < 0 or speed < 0:
        return "invalid"
    else:
        d = dmg * speed
        if time == "minute":
            return d * 60
        elif time == "hour":
            return d * 3600
        return d
    
dmg = int(input())
speed = int(input())
time = input()
print(damage(dmg, speed, time))