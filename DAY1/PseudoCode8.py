n=int(input("enter the number"))
square=(n*n)
digits=len(str(n))
right=square%10**digits
left=square//10**digits
if left+right==n:
    print("Keprekar Number")
else:
    print("Not Keprekar Number")