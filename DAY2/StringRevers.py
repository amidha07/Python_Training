name=input("enter the string:")
mid=len(name)//2
# name[start:end]
FirstPart=name[:mid]
SecondPart=name[mid:]
# Reversal
revFirstPart=FirstPart[::-1]
revSecondPart=SecondPart[::-1]
result=revFirstPart+revSecondPart
print(result)