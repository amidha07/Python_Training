w=int(input("enter number of wheels"))
v=int(input("enter number of vehicles"))

num_fw=(w-2*v)
num_tw=(v-num_fw)

print("num_fw=",num_fw)
print("num_tw=",num_tw)