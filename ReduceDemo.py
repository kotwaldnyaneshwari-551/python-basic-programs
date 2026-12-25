from functools import reduce
def CheckEven(No):
    return (No % 2 == 0)

def Increment(No):
    return No + 1

def Addition(A,B):
    return A+B

def main():
    Data = [1,2,3,4,5,6]
    print ("Input data:",Data)

    FData = list(filter(CheckEven,Data))
    print("Data after filter:",FData)

    MData = list(map(Increment,Data))
    print("Data after map:",MData)

    RData = list(reduce(Addition,Data))
    print("Data after reduce:",RData)
if __name__ ==" __main__":
    main()