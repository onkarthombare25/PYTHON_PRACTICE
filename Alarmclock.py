from datetime import datetime
from playsound import playsound

def validate_time(alarm_time ):
    if len(alarm_time)!=11:
        return "invalid time formate please try again "
    else:
        if int(alarm_time[0.2]) >12:
            return "invalid hour formate try again "
        elif int(alarm_time[3.5]) >59:
            return "invalid minute formate try again "
        elif int(alarm_time[6:8]) >59:
            return "invalid second formate try again "
        else:
            return "ok"


while True:
    alarm_time = input("enter time in HH:MM:SS AM?/PM format: ")
    validate = validate_time(alarm_time.lower())
    if validate != ('ok:'):
        print(validate)
    else:
        print(f"setting alarm for{alarm_time}")
        break

alarm_hour = alarm_time[0:2]
alarm_min = alarm_time[3:5]
alarm_sec = alarm_time[6:8]
alarm_perid = alarm_time[9:].upper()

while True:
    now = datetime.now()

    current_hour = now.strftime("%I")
    current_min = now.strftime("%m")
    current_sec = now.strftime("%s")
    current_period = now.strftime("%p")
    if alarm_perid == current_period:
        if alarm_hour == current_hour:
            if alarm_min == current_min:
                if alarm_sec == alarm_sec:
                    print("wake up")
                    playsound("")
                    break
