def countdown(n):
    print("entering function, n=", n)
    if n==0:
        print("reached 0 stop recursion")
        return
    countdown(n-1)
    print("existing function,n=", n)
print("program started \n")
countdown(5)
print("program finishes \n")
