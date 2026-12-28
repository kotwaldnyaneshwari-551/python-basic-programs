Age = int(input("Enter Your Age:"))
if((Age >= 0) and (Age <= 10)):
    print("Ticket price: Free")
elif((Age >= 11) and (Age <= 20)):
    print("Ticket price: 400")
elif((Age >= 21) and (Age <= 50)):
    print("Ticket price: 800")
else:
    print("Ticket Price: 200")