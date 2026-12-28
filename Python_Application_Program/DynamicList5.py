def summation(Values):
    sum = 0

    for x in Values:
            sum = sum + x
    return sum

def main():
    Data = []

    Size = int(input("Enter number of elements : "))

    print("Please enter the elements : ")

    for i in range(Size):
        No = int(input())
        Data.append(No)

    Answer = summation(Data)

    print("summation is:",Answer)
if __name__ == "__main__":
    main()