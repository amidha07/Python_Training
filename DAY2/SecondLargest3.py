a=int(input("a:"))
b=int(input("b:"))
c=int(input("c:"))
if (a>=b and a<=c) or (a<=b and a>=c):
    print("a is second largest")
elif (b>=c and b<=c) or (b<=a and b>=c):
    print("b is second largest")
else:
    print("c is second largest")
