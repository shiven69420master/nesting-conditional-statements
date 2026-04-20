medical_cause=input("Do you have a medical cause? (Y/N): ").strip().upper()
if medical_cause == "Y":
    print("Youre allowed to take the exam")
else:
    attendance=int(input("Enter your attendance: "))
    if attendance >= 75:
        print("Youre allowed to take the exam")
    else:
        print("Not allowed, sorry:)")        