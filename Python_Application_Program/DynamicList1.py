def main():
    Data = []

    size = int(input("Enter Number of Elements:"))

    print("Please Enter the Elemnts:")

    for i in range(size):
        No = int(input())
        Data.append(No)

    print("User entered Data:",Data)


if __name__ == "__main__":
    main()