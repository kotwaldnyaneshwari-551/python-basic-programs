def Area(PI = 3.1415, Radius): #error
    Result = None
    Result = Radius *Radius*PI
    return Result

def main():
    Ans = Area(10.5)
    print(Ans)
    
    Ans = Area(10.5,7.5)
    print(Ans)

    Ans = Area(PI=7.5 ,Radius=10.5)
    print(Ans)

if __name__ == "__main__":
    main()