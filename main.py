a = float(input("Enter your Math score: "))
b = float(input("Enter your AES score: "))
c = float(input("Enter your Physics score: "))
d = float(input("Enter your Programming score: "))

if a<0 or b<0 or c<0 or d<0 or a>100 or b>100 or c>100 or d>100:
    print("Error! Your score can not be less than 0 or greater than 100.")
else:
    if a<40 or b<40 or c<40 or d<40:
        print("you do not pass!")
    elif ((a+b+c+d)/4) < 60:
        print("you do not progress!")
    else:
        print("Thank you!")