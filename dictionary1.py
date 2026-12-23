def process(a):
    li=a
    print(li)


def process2(a,b):
    c=a+b
    return c

print(process2(5,6))
li=[4,4,5,5,8,8,6]

d = {}

for i in li:
    d[i] = li.count(i)
print(d)

for i in d.keys():
    print(i,"is repeated",d[i])

    







