n=int(input("enter the number"))
if (n>0 and n<=100):
    print("Bill=",1.50*n)
elif (n<=200):
    print("Bill=",((2.50*(n-100))+(100*1.50)))
else:
    print("Bill=",(100*1.50)+(2.50*100)+(4*(n-200)))