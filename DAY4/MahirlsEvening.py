day=input('enter the day').strip()
attendees=int(input('enter the attendees'))
def classifysuccessofparty(day,attendees):
    weekdays=['MON','TUE','WED','THU']
    weekends=['FRI','SAT','SUN']
    
    if day not in weekdays and day not in weekends:
        return "invalid attendees"
    if day in weekdays:
        if 700<=attendees<=1000:
            return "succesfull"
        else:
            return "unsuccesfull"
    if day in weekends:
        if attendees>=1500:
            return "successful"
        else:
            return "unsuccessfull"
print(classifysuccessofparty(day,attendees))