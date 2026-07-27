n=int(input("enter the number"))
c100=n//100
n=n%100
c50=n//50
n=n%50
c20=n//20
n=n%20
c5=n//5
n=n%5
c2=n//2
n=n%2
c1=n//1
n=n%1
sum=c100+c50+c20+c5+c2+c1
print(sum)