""" 
name='abhay'
for i in range(len(name)):
    print(name[i])
    """

fruits=["mango","apple","kela"]
fruits[1]="aam"
fruits.insert(0,"suar")
print(fruits)

input=[1,2,3,4,5,6]
lst1=[]
lst2=[]
for x in input:
    if x%2==0:
        lst1.append(x)
    else:
        lst2.append(x)

print(lst1)
print(lst2)