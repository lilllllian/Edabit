def how_many_seconds(hours):
    return (hours*60)*60
   
try: 
    hours = int(input())
    print(how_many_seconds(hours))
except:
    pass

    