students=[
    ("Abhirami",30),
    ("Amidha",23),
    ("Ann",20)
]
sorted_students=sorted(
    students,
    key=lambda x:x[1]
)
print(sorted_students)