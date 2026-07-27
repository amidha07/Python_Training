def isPalindrome(x):
        reversed=0
        if x<0 or (x%10==0 and x!=0):
            print(False)

        while x>reversed:
            digit=x%10
            reversed=reversed*10+digit
            x//=10
        return x==reversed or x==reversed//10
x=int(input("enter input"))
print(isPalindrome(x))