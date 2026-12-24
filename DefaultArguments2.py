def Area(Radius,PI = 3.1415):
    Result = None
    Result = Radius *Radius*PI
    return Result

def main():
    Ans = Area(10.5)
    print(Ans)
    
    Ans = Area(10.5,3.1415)
    print(Ans)

    Ans = Area(PI=3.1415,Radius=10.5)
    print(Ans)

if __name__ == "__main__":
    main()