ID=list(map(str,input("enter the list:").split()))
for id in ID:
    if ID.count(id)==1:
        print(id,end=" ")
    
