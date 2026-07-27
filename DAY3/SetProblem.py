numbers=list(map(int,input("Enter the Numbers:").split()))

if len(numbers)==len(set(numbers)):
    print(False)
else:
    print(True)