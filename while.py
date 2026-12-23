li=[2,3,4,5,6]

i=0
j=len(li)-1

while i<=j:

    temp=li[i]
    li[i]=li[j]
    li[i]=temp

    i=i+1
    j=j-1

print(li)
