a=int(input("a:"))
b=int(input("b:"))
c=int(input("c:"))
d=int(input("d:"))
if a>=b and a>=c and a>=d:
    print("a is largest")
elif b>=c and b>=d:
    print("b is largest")
elif c>=d:
    print("c is largest")
else:
    print("d is largest")