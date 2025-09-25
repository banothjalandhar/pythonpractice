def LineraSearch():

    x=list(map(int, input("Enter space-separated numbers: ").split()))
    y=int(input("eneter  a num to serach:"))
    for i,j in enumerate(x):
        if j == y :
            print(y,"is at index",i)

LineraSearch()