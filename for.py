li=[4,5,6,7,8]

j=len(li)-1

for i in range(0,((len(li)//2)+1)):
    temp=li[i]
    li[i]=li[j]
    li[j]=temp

    j=j-1

print(li)

for j in li:
    print(j)

