#python Demo.py
#python Demo.py 21 7
#python Demo.py --u
#python Demo.py --h

import sys

def main():
    if(len(sys.argv) == 1):
        print("Unable to proceed ")
        print("use --h for getting help")
        print("use --u for getting the usage of automation script")
        return
    
    if(len(sys.argv) == 2):
        if(sys.argv[1] == "--h" or sys.argv[1] == "--H"):
            print("for division enter 2 numbers seprated by space")

            print(f"Example: python {sys.argv[0]} 21 7")
            return

        elif(sys.argv[1] == "--u" or sys.argv[1] == "--U"):
            print(f"usage: python {sys.argv[0]} 21 7")
            print("First argument : Any integer")
            print("Second argument : Any integer")
            return

        else:
            print("Invalid flag: use either --h or --u ")
            return 

    if (len(sys.argv) !=3):
        print("Invalid no of arguments")
        return 
    
        print("-"*41)
    print("----- Marvellous Automations System -----")
    print("-"*41)
        
    No1 = int(sys.argv[1])
    No2 = int(sys.argv[2])

    Ans = No1 / No2

    print("Division is : ",Ans)

    print("-"*41)
    print("--------------- Thank you ---------------")
    print("-"*41)

if __name__ == "__main__":
    main()
