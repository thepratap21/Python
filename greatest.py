list=[10,8,20,89,34,56]
max=list[0]
index=0
for x in range(len(list)):
    if list[x]>max:
        max=list[x]
        index=x
print(max)
print(index)