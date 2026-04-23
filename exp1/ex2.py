temp=str(input("enter the temperature warm/cold:"))
hum=str(input("enter the humidity dry/humid:"))
if temp=="warm":
    if hum=="dry":
        print("play basketball")
    elif hum=="humid":
        print("play tennis")
    else:
        print("invalid humidity")
elif temp=="cold":
    if hum=="dry":
        print("play cricket")
    elif hum=="humid":
        print("swim")
    else:
        print("invalid humidity")
else:
    print("invalid temperature") 