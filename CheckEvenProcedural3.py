def CheckEven(No):
    if (No % 2 == 0):
        return True
    else:
        return False
    
Result = CheckEven(11)

if (Result == True):
    print("Number is even")
else:
    print("Number is odd")