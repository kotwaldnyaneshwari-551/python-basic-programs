import Arithmetic as AR

def main():
    Value1 = int(input("Enter first number:"))
    Value2 = int(input("Enter second number:"))

    Ans = AR.Addition(Value1 , Value2)
    print("Addition is:" ,Ans)

    Ans = AR.Substraction(Value1 , Value2)
    print("Substraction is:" ,Ans)

    Ans = AR.Multiplication(Value1 ,Value2)
    print("Multiplication is:", Ans)

    Ans = AR.Division(Value1 ,Value2)
    print("Division is:" , Ans)
    
if __name__ == "__main__":
    main()
    