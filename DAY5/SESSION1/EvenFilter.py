numbers=list(map(int,input("enter the numbers:").split()))
even=list(filter(lambda x:x%2==0,numbers))
print(even)