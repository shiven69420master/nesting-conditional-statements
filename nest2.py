print("Select your ride")
print("1. Car")
print("2. Bike")
choice = int(input("Enter your choice :) : "))
if choice == 1:
    print("1. Mitsubishi")
    print("2. GTR Nissan")
    print("3. Toyota")
    choice2= int(input("Choose your car :) :"))
    if choice2==1:
        print("You have selected Mitsubishi")
    elif choice2==2:
        print("You have selected GTR Nissan, nocie")
    elif choice2==3:
        print("You have selected Toyota :) ")
    else:
        print("Invalid choice :-)")
elif choice==2:
    print("1. Scooty\n")
    print("2. Scooter\n")
    choice2=int(input("Choose your bike :) : "))
    if choice2==1:
        print("You chose scooty")
    elif choice2==2:
        print("You chose scooter")
    else:
        print("Invalid choice")
else:
    print("Invalid choice ")
