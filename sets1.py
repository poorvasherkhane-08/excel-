print("enter the amount of values u want to put")

n=int(input())

li=[]

for i in range (0,n,1):
    p=int(input("enter the number"))
    li.append(p)
print(li) 

d=set(li)
li=list(d)
print(li)


