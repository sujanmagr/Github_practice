percentage=int(input("Enter your +2 Percentage: "))

if percentage>=90:
    if percentage>100:
        print("Invalid percentage")
    
    else:
        print("Congrats! You got A+ Grade.")

elif percentage>=80:
    print("Congrats! You got A Grade.")

elif percentage>=70:
    print("Congrats! You got B Grade.")

elif percentage>=60:
    print("Congrats! You got C Grade.")

elif percentage>=50:
    print("Congrats! You got D Grade.")

else:
    print("You got no grade.")