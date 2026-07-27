size=int(input("in mm"))
if 0<=size<=1:
    print("no rain")
elif 2<=size<5:
    print("light rain")
elif 5<=size<10:
    print("moderate rain")
else:
    print("heavy rain")