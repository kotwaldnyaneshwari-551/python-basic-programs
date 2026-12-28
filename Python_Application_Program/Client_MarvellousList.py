import MarvellousList

def main():
    Data = []

    size = int(input("Enter a number of Elements:"))

    print("Please enter a number:")

    for i in range(size):
        No = int(input())
        Data.append(No)

    Answer = MarvellousList.summation(Data)

    print("Summation is:",Answer)

if __name__ == "__main__":
    main()