def fib():
    z=int(input("enter a num: "))
    i=1
    x,y=0,1
    print(x)
    while i<z:
        print(y)
        x,y=y,x+y
        i+=1
fib()