# using for loop

arr=[]

n=int(input("Enter no of elements you want to insert"))

for i in range(n):
    x=int(input("Enter element"))
    arr.append(x)
print(arr)


# using while loop

list=[]
while True:
    n=input("Enter a number you want to enter or enter 'stop' to exit")
    if n.lower()=='stop':
        break
    list.append(int(n))

print(list)

