from Arithmetic import Addition, Subtraction , Multiplication , Division

def main():
    Value1 = int(input("Enter first number:"))
    Value2 = int(input("Enter second number:"))

    Ans = Addition(Value1 , Value2)
    print("Addition is:" ,Ans)

    Ans = Subtraction(Value1 , Value2)
    print("Substraction is:" ,Ans)

    Ans = Multiplication(Value1 ,Value2)
    print("Multiplication is:", Ans)

    Ans = Division(Value1 ,Value2)
    print("Division is:" , Ans)
    
if __name__ == "__main__":
    main()
    